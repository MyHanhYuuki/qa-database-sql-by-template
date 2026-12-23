"""Functions of the rental flow (feature pagila-rental-payment, AC-1, AC-2).

film_in_stock and inventory_held_by_customer are checked against the independent queries of casebook.md (base tables,
no Pagila function), never against their own body (DB-19). Inputs are chosen on the copy of the run through q.oracle
(base tables only), so no id of the sample data is pinned in the test. Data layer: snapshot (TC-001, TC-003) and
transaction (TC-002, TC-004, rolled back by the fixture)."""
import pytest

pytestmark = pytest.mark.feature("pagila-rental-payment")

IN_STOCK = "select * from public.film_in_stock(%s, %s)"
# Independent expected value of AC-1 (casebook.md, "Truy vấn kỳ vọng độc lập")
AVAILABLE = """
    select i.inventory_id
    from public.inventory i
    where i.film_id = %s and i.store_id = %s
      and not exists (select 1 from public.rental r where r.inventory_id = i.inventory_id and r.return_date is null)
    """
# Input partitions of TC-001 (base tables only)
PAIR_WITH_RENTED_COPY = """
    select i.film_id, i.store_id from public.inventory i
    join public.rental r on r.inventory_id = i.inventory_id and r.return_date is null
    order by 1, 2 limit 1
    """
PAIR_ALL_AVAILABLE = """
    select i.film_id, i.store_id from public.inventory i
    group by 1, 2
    having bool_and(not exists (select 1 from public.rental r where r.inventory_id = i.inventory_id and r.return_date is null))
    order by 1, 2 limit 1
    """
PAIR_OTHER_STORE_ONLY = """
    select i.film_id, (select min(s.store_id) from public.store s where s.store_id <> min(i.store_id))
    from public.inventory i
    group by i.film_id having count(distinct i.store_id) = 1
    order by 1 limit 1
    """
PAIR_NO_COPY = """
    select f.film_id, 1 from public.film f
    where not exists (select 1 from public.inventory i where i.film_id = f.film_id)
    order by 1 limit 1
    """
FREE_COPY = """
    select i.inventory_id, i.film_id, i.store_id from public.inventory i
    where not exists (select 1 from public.rental r where r.inventory_id = i.inventory_id and r.return_date is null)
    order by 1 limit 1
    """
PEOPLE = "select min(c.customer_id), min(s.staff_id) from public.customer c cross join public.staff s"
RENT = ("insert into public.rental(rental_date, inventory_id, customer_id, staff_id) "
        "values (now(), %s, %s, %s) returning rental_id")
RETURN = "update public.rental set return_date = now() where rental_id = %s"


@pytest.mark.tc("TC-001")
@pytest.mark.sut("public.film_in_stock")
def test_film_in_stock_matches_independent_query_per_partition(pagila, q):
    pairs = {
        "có bản đĩa đang thuê": q.oracle(pagila, PAIR_WITH_RENTED_COPY)[0],
        "mọi bản đĩa sẵn": q.oracle(pagila, PAIR_ALL_AVAILABLE)[0],
        "chỉ có ở cửa hàng kia": q.oracle(pagila, PAIR_OTHER_STORE_ONLY)[0],
        "phim không có bản đĩa": q.oracle(pagila, PAIR_NO_COPY)[0],
    }
    diff = {}
    for name, (film, store) in pairs.items():
        got = sorted(q.sut(pagila, IN_STOCK, (film, store)))
        want = sorted(q.oracle(pagila, AVAILABLE, (film, store)))
        if got != want:
            diff[name] = {"film": film, "store": store, "got": got, "want": want}
    assert diff == {}
    # the two partitions without a copy in the store give an empty set; the others are not empty
    assert q.sut(pagila, IN_STOCK, pairs["chỉ có ở cửa hàng kia"]) == []
    assert q.sut(pagila, IN_STOCK, pairs["phim không có bản đĩa"]) == []
    assert q.sut(pagila, IN_STOCK, pairs["mọi bản đĩa sẵn"]) != []
    # NULL input: empty set (Q13)
    assert q.sut(pagila, IN_STOCK, (None, pairs["mọi bản đĩa sẵn"][1])) == []


NEW_COPY_OF = "insert into public.inventory(film_id, store_id) values (%s, %s) returning inventory_id"


@pytest.mark.tc("TC-002")
@pytest.mark.sut("public.film_in_stock")
def test_copy_leaves_and_comes_back_to_stock(pagila, q):
    _, film, store = q.oracle(pagila, FREE_COPY)[0]
    customer, staff = q.oracle(pagila, PEOPLE)[0]
    # a copy never rented is in stock (AC-1); the snapshot has no such copy, so the test adds one
    copy = pagila.execute(NEW_COPY_OF, (film, store)).fetchone()[0]
    fresh = sorted(q.sut(pagila, IN_STOCK, (film, store)))
    assert (copy,) in fresh
    assert fresh == sorted(q.oracle(pagila, AVAILABLE, (film, store)))
    rental = pagila.execute(RENT, (copy, customer, staff)).fetchone()[0]
    rented = sorted(q.sut(pagila, IN_STOCK, (film, store)))
    assert (copy,) not in rented
    assert rented == sorted(q.oracle(pagila, AVAILABLE, (film, store)))
    pagila.execute(RETURN, (rental,))
    back = sorted(q.sut(pagila, IN_STOCK, (film, store)))
    assert (copy,) in back
    assert back == sorted(q.oracle(pagila, AVAILABLE, (film, store)))


HELD_ONE_OPEN = """
    select i.inventory_id, public.inventory_held_by_customer(i.inventory_id)
    from public.inventory i
    where i.inventory_id in (select inventory_id from public.rental where return_date is null group by inventory_id having count(*) = 1)
    """
HELD_NONE_OPEN = """
    select count(*) from public.inventory i
    where not exists (select 1 from public.rental r where r.inventory_id = i.inventory_id and r.return_date is null)
      and public.inventory_held_by_customer(i.inventory_id) is not null
    """
# Independent expected value of AC-2 (casebook.md)
OPEN_RENTAL_CUSTOMER = """
    select r.inventory_id, r.customer_id
    from public.rental r
    where r.return_date is null
      and r.inventory_id in (select inventory_id from public.rental where return_date is null group by inventory_id having count(*) = 1)
    """


@pytest.mark.tc("TC-003")
@pytest.mark.sut("public.inventory_held_by_customer")
def test_held_by_customer_matches_open_rentals(pagila, q):
    got = sorted(q.sut(pagila, HELD_ONE_OPEN))
    want = sorted(q.oracle(pagila, OPEN_RENTAL_CUSTOMER))
    assert want, "không có bản đĩa nào có đúng một lượt thuê mở: lớp tương đương rỗng"
    assert got == want
    # copies with no open rental: NULL for every one of them
    assert q.sut(pagila, HELD_NONE_OPEN) == [(0,)]


HELD = "select public.inventory_held_by_customer(%s)"


@pytest.mark.tc("TC-001")
def test_oracle_queries_are_the_ones_of_the_casebook():
    """The two independent queries of this file are the approved ones of casebook.md (review S-07)."""
    from pathlib import Path

    text = (Path(__file__).resolve().parents[1] / "qa-runs" / "pagila-rental-payment" / "casebook.md").read_text(
        encoding="utf-8")
    blocks = [b.split("```", 1)[0] for b in text.split("```sql")[1:]]

    def norm(s):
        return " ".join(s.split()).rstrip(";")

    assert norm(AVAILABLE) in {norm(b) for b in blocks}
    assert norm(OPEN_RENTAL_CUSTOMER) in {norm(b) for b in blocks}
NEW_COPY = "insert into public.inventory(film_id, store_id) values (%s, %s) returning inventory_id"
SOME_FILM_STORE = "select min(f.film_id), min(s.store_id) from public.film f cross join public.store s"


@pytest.mark.tc("TC-004")
@pytest.mark.sut("public.inventory_held_by_customer")
def test_held_by_customer_follows_the_rental_life_cycle(pagila, q):
    # q.oracle only picks inputs here; the expected values are set by the test itself (NULL, customer, NULL)
    film, store = q.oracle(pagila, SOME_FILM_STORE)[0]
    customer, staff = q.oracle(pagila, PEOPLE)[0]
    copy = pagila.execute(NEW_COPY, (film, store)).fetchone()[0]
    assert q.sut(pagila, HELD, (copy,)) == [(None,)]  # never rented
    rental = pagila.execute(RENT, (copy, customer, staff)).fetchone()[0]
    assert q.sut(pagila, HELD, (copy,)) == [(customer,)]  # expected value set by the test itself
    pagila.execute(RETURN, (rental,))
    assert q.sut(pagila, HELD, (copy,)) == [(None,)]  # returned
