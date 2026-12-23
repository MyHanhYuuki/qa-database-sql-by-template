-- Bước 1: đọc định nghĩa đối tượng trong phạm vi (chỉ đọc catalog)
select p.proname, pg_get_function_identity_arguments(p.oid) as args, p.prosecdef, l.lanname, p.provolatile from pg_proc p join pg_namespace n on n.oid = p.pronamespace join pg_language l on l.oid = p.prolang where n.nspname = 'public' and p.proname in ('film_in_stock','film_not_in_stock','inventory_held_by_customer','inventory_in_stock','last_updated','get_customer_balance','rewards_report','last_day');
select pg_get_functiondef('public.film_in_stock(integer,integer)'::regprocedure) as def;
select pg_get_functiondef('public.inventory_held_by_customer(integer)'::regprocedure) as def;
select pg_get_functiondef('public.inventory_in_stock(integer)'::regprocedure) as def;
select pg_get_functiondef('public.last_updated()'::regprocedure) as def;
select c.relname, t.tgname, pg_get_triggerdef(t.oid) as def from pg_trigger t join pg_class c on c.oid = t.tgrelid where not t.tgisinternal and c.relname in ('rental','payment','inventory','customer','film','staff','store') order by 1;
select c.conrelid::regclass as tbl, c.conname, c.contype, pg_get_constraintdef(c.oid) as def from pg_constraint c where c.conrelid in ('public.rental'::regclass,'public.payment'::regclass,'public.inventory'::regclass) order by 1,2;
select a.attname, format_type(a.atttypid, a.atttypmod) as type, a.attnotnull, pg_get_expr(d.adbin, d.adrelid) as dflt from pg_attribute a left join pg_attrdef d on d.adrelid = a.attrelid and d.adnum = a.attnum where a.attrelid = 'public.rental'::regclass and a.attnum > 0 and not a.attisdropped order by a.attnum;
select a.attname, format_type(a.atttypid, a.atttypmod) as type, a.attnotnull, pg_get_expr(d.adbin, d.adrelid) as dflt from pg_attribute a left join pg_attrdef d on d.adrelid = a.attrelid and d.adnum = a.attnum where a.attrelid = 'public.payment'::regclass and a.attnum > 0 and not a.attisdropped order by a.attnum;
select pg_get_partkeydef('public.payment'::regclass) as partkey, count(*) as partitions, min(pg_get_expr(c.relpartbound, c.oid)) as first_bound, max(pg_get_expr(c.relpartbound, c.oid)) as last_bound from pg_inherits i join pg_class c on c.oid = i.inhrelid where i.inhparent = 'public.payment'::regclass;
select pg_get_expr(c.relpartbound, c.oid) as bound, c.relname from pg_inherits i join pg_class c on c.oid = i.inhrelid where i.inhparent = 'public.payment'::regclass order by 2;
select indexrelid::regclass, pg_get_indexdef(indexrelid) from pg_index where indrelid in ('public.rental'::regclass,'public.payment'::regclass,'public.inventory'::regclass);
