# Tài liệu core (core)

Tài liệu đúng với mọi kiểu test: quy tắc, nguyên tắc pipeline, bài học, chuẩn tài liệu, thuật ngữ, nguồn, danh sách kiểm mở / đóng đồ án, khung mẫu.

- **File**: 11 file `*-core.md`
- **Đích khi copy**: `docs/qa-kit/` giữ tên; README này thành `readme-core.md`, khung bản đồ thành `README.md`
- **Mã**: `C-nn` (quy tắc), `LC-nn` (bài học), `CK-KICKOFF-nn`, `CK-CLOSE-nn` (danh sách kiểm)
- **Cặp với topic**: mỗi file `<loại>-core.md` có thể có `<loại>-<topic>.md` ở topic; quy tắc topic thắng khi trái nhau

## Mục tiêu

- Giữ phần dùng lại được cho mọi topic, để topic chỉ viết phần riêng của công cụ, đối tượng test.
- Quy ước link: README này và các file core cùng nằm ở `docs/qa-kit/` sau khi copy, nên link file core bằng tên trần đúng ở cả kit lẫn đồ án; file của topic, agent ghi tên trong dấu `…` (file core không link tới một topic cụ thể).

## File

| File | Là gì | Dùng khi nào | Ai đọc | Ai ghi |
|---|---|---|---|---|
| `rules-core.md` | 12 lời dặn và quy tắc `C-01` → `C-50`, mỗi khối có Hiệu lực, Nguồn | Mọi bước; trước khi làm | Orchestrator, mọi agent, người làm cùng | Người giữ kit (quy tắc mới đi qua vòng bài học) |
| `pipeline-principles-core.md` | Vai, luật vận hành, cổng HITL (gồm HITL #0 tiếp nhận), vòng của một bước, luật lượt 2, chạy thử, trạng thái, tạm dừng, hoàn tất, khung bước `[0]` → `[9]`, nhóm nhãn kết quả, giao thức điều phối | Viết hay đọc pipeline, lệnh điều phối của topic; khi luật soát không rõ | Orchestrator, mọi agent | Người giữ kit |
| `lessons-learned-core.md` | Bài học `LC-01` → `LC-24` và vòng đưa bài học về kit (mục 3, có sơ đồ) | qa-reviewer đọc cột "Lần sau soi chỗ nào" trước mỗi lượt; đóng đồ án | qa-reviewer, mọi agent | Người giữ kit, sau mỗi đồ án |
| `doc-standard-core.md` | Chuẩn trình bày md: mở đầu, thân bài, nguồn, mã, file agent, sơ đồ, ghi file bằng script, README thư mục, giọng văn của tài liệu | Viết hay sửa bất kỳ file md nào | Mọi agent viết tài liệu, qa-reviewer | Người giữ kit |
| `glossary-core.md` | Thuật ngữ chung theo 6 nhóm | Gặp thuật ngữ lạ | Mọi người | Người giữ kit |
| `sources-core.md` | Mã nguồn P, L, O, K, B; mục nguồn đã đi đâu; sổ xung đột; nội dung không đưa vào; giấy phép; quyết định chủ kit 1–32 (mục 6); mã soát và đề xuất F, ADD, SQ, SP, ST… (mục 7) | Tra gốc một quy tắc, bài học; giải xung đột; tra "quyết định chủ kit n" hay một mã soát | Người giữ kit, qa-reviewer | Người giữ kit |
| `kickoff-checklist-core.md` | `CK-KICKOFF-01` → `21`, `CK-CLOSE-01` → `08`; bảng copy; khung `CLAUDE.md`, `docs/ai-log.md` của đồ án | Nhận yêu cầu test, mở đồ án, đóng đồ án hay kết thúc đợt test | AI mở đồ án, người duyệt | Người giữ kit |
| `template-intake-core.md` | Khung trống `intake.md`: yêu cầu, nguồn, phạm vi, đích được phép, `RN-nn`, xung đột, nguồn spec | Bước tiếp nhận `[0a]`, trước HITL #0 (CK-KICKOFF-18) | Agent `intake`, người duyệt | Đồ án điền mỗi feature; kit giữ khung |
| `template-test-plan-core.md` | Khung trống kế hoạch kiểm thử (ISO/IEC/IEEE 29119-3 rút gọn) | Mở đồ án, trước feature đầu tiên (CK-KICKOFF-14) | Orchestrator, người duyệt | Đồ án điền bản của mình; kit giữ khung |
| `template-test-completion-report-core.md` | Khung trống báo cáo hoàn tất kiểm thử (ISTQB CTFL v4.0.1 mục 5.3.2) | Hết đợt test (CK-CLOSE-05) | Orchestrator lập, qa-reviewer soát | Đồ án điền; kit giữ khung |
| `template-qa-kit-map-core.md` | Khung bản đồ `docs/qa-kit/README.md` của đồ án: sơ đồ quan hệ file, bảng "Tra nhanh" theo chủ đề, thứ tự hiệu lực. Ở đồ án không có file tên này: bản đã điền là `docs/qa-kit/README.md` | Ngay sau khi copy kit (CK-KICKOFF-07) | AI mở đồ án | Đồ án điền một lần; kit giữ khung |

## Quan hệ giữa file core và với topic

Sơ đồ cho thấy file core nào dẫn tới file nào và nối với file cùng loại của topic. Hình khối: hình bình hành = file (nhóm "topic" là file cùng loại của topic, `topic` thay cho tên topic); bo tròn = máy kiểm; nét đứt = quan hệ tra cứu.

```mermaid
flowchart LR
    subgraph CORE["core"]
        KO[/"kickoff-checklist-core<br/>mở, đóng đồ án"/]
        RC[/"rules-core<br/>C-nn"/]
        PP[/"pipeline-principles-core<br/>vai, cổng, vòng soát"/]
        LC[/"lessons-learned-core<br/>LC-nn, vòng bài học"/]
        DS[/"doc-standard-core<br/>chuẩn md, mã, sơ đồ"/]
        SC[/"sources-core<br/>nguồn, sổ xung đột"/]
        TM[/"template-*-core<br/>tiếp nhận, kế hoạch, báo cáo, bản đồ"/]
    end
    subgraph TOP["topic"]
        RT[/"rules-topic<br/>PW-nn"/]
        PT[/"pipeline-topic<br/>bước, agent"/]
        LT[/"lessons-learned-topic<br/>LPW-nn"/]
        SE[/"setup-env-topic<br/>phiếu"/]
    end
    CK(["check-kit<br/>chỉ ở kit"])
    KO -- "phiếu trước" --> SE
    KO -- "điền" --> TM
    RC -- "topic thêm, thắng khi trái" --> RT
    PP -- "cụ thể hóa" --> PT
    LC -- "cùng quy ước" --> LT
    LC -- "sinh quy tắc" --> RC
    LT -- "sinh quy tắc" --> RT
    SC -. "gốc của mã" .-> RC
    SC -. "gốc của mã" .-> RT
    DS -. "chuẩn trình bày" .-> TM
    CK -. "kiểm mã, số, link" .-> SC

    classDef agent fill:#E1F5EE,stroke:#1D9E75,color:#1b1b1b
    classDef review fill:#E8E6FA,stroke:#6a5fc9,color:#1b1b1b
    classDef human fill:#FAEEDA,stroke:#BA7517,color:#1b1b1b
    classDef file fill:#FAECE7,stroke:#D85A30,color:#1b1b1b
    class KO,RC,PP,LC,DS,SC,TM,RT,PT,LT,SE file
    class CK review
```

Đọc sơ đồ:

- Mỗi cặp core / topic đọc theo thứ tự core trước, topic sau (thứ tự đọc ở khung `CLAUDE.md`, [kickoff-checklist-core.md](kickoff-checklist-core.md) mục 4).
- Bài học sinh quy tắc: vòng đưa bài học về kit có sơ đồ riêng ở [lessons-learned-core.md](lessons-learned-core.md) mục 3; README không vẽ lại.
- `sources-core.md` là gốc của mọi mã: dòng **Nguồn** của từng khối trỏ về bảng mục 2 và sổ xung đột mục 3.

Thứ tự đọc khi mở đồ án: [kickoff-checklist-core.md](kickoff-checklist-core.md) → [rules-core.md](rules-core.md) → [pipeline-principles-core.md](pipeline-principles-core.md) → [lessons-learned-core.md](lessons-learned-core.md) → [doc-standard-core.md](doc-standard-core.md); khi cần: [glossary-core.md](glossary-core.md), [sources-core.md](sources-core.md), các khung `template-*-core.md`.

## Liên hệ với thư mục khác

- Sau khi copy: mọi file core (trừ khung bản đồ, đã thành `docs/qa-kit/README.md`), file md của topic và README này (`readme-core.md`) nằm chung `docs/qa-kit/`; tên thư mục `core/`, `topics/<topic>/`, `agents/` dưới đây là của repo kit.
- `topics/<topic>/`: file cùng loại của topic (`rules-`, `pipeline-`, `lessons-learned-`, `glossary-`); sau khi copy nằm cùng `docs/qa-kit/` (README của topic thành `readme-<topic>.md`).
- `agents/`, `commands/`: agent và orchestrator đọc file core qua đường dẫn `docs/qa-kit/<file>` (nhãn **Tra mã** của agent).
- `tools/check-kit.mjs` (chỉ ở kit, không copy sang đồ án): kiểm mã, số liệu ghi trong file, link, sơ đồ của file core.

## Nguồn

- Bảng file: phần mở đầu của từng file core (kit v0.1); quan hệ core / topic: `rules-core.md` mục 1, `doc-standard-core.md` mục 9, 11.
- Quy ước README và tên khi copy: quyết định chủ kit 22.
- v0.2 (cụm 8-0): `template-intake-core.md` mới (quyết định chủ kit 30, 32).
