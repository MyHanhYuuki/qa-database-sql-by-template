# Lệnh điều phối (commands)

Lệnh slash điều phối pipeline QA: mỗi topic một lệnh mỏng gọi agent theo thẻ bước và qa-reviewer, dừng ở cổng của người, chạy tiếp từ file kết quả.

- **Lệnh**: 4 lệnh `qa-orchestrator-<topic>.md`, mỗi topic một lệnh; người dùng gõ `/qa-orchestrator`
- **Đích khi copy**: lệnh của topic thành `.claude/commands/qa-orchestrator.md`; README này thành `docs/qa-kit/readme-commands.md`
- **Giao thức chung**: `pipeline-principles-core.md` mục 12; lệnh chỉ giữ phần riêng của topic (mục 12.7)
- **Luật chung**: lệch với pipeline thì sửa cả hai cùng commit (C-31)

## Mục tiêu

- Mỗi topic có pipeline thẳng, không nhánh theo topic trong một file; topic mới thêm lệnh mới, không sửa lệnh của topic cũ (hướng dẫn PM v0.2 mục 3.2).
- Luật vận hành chung (vòng soát, lượt 2, luật trước lần chạy chính thức, phiếu HITL, vòng sửa testware, chạy tiếp, trạng thái `.qa-state.json`) nằm một chỗ ở core; lệnh trích số mục.
- Quy ước link: README này được copy sang `docs/qa-kit/`, còn file lệnh nằm ở `.claude/commands/`, nên tên file ghi trong dấu `…`, không làm link.

## File

| File | Là gì | Dùng khi nào | Ai đọc | Ai ghi |
|---|---|---|---|---|
| `qa-orchestrator-web-api-playwright.md` | Lệnh `/qa-orchestrator <feature> [--from=<bước>]` của topic web-api-playwright: bảng bước trỏ thẻ bước, tiếp nhận `[0a]` và HITL #0, khuôn trạng thái, lệnh máy kiểm, chạy chính thức, chạy thử | Người dùng đưa yêu cầu test; bắt đầu hay chạy tiếp một feature; test lại sau khi bug được sửa | Claude Code (phiên chính) khi người dùng gõ lệnh | Người giữ kit; đổi thì cập nhật `pipeline-web-api-playwright.md` cùng commit (C-31) |
| `qa-orchestrator-security-web-api.md` | Lệnh `/qa-orchestrator <feature> [--from=<bước>]` của topic security-web-api: bảng bước gồm `[4z]`, luật RoE và kiểm đích trước mỗi bước gửi request, khuôn trạng thái, lệnh quét | Người dùng đưa yêu cầu kiểm thử bảo mật; bắt đầu hay chạy tiếp một feature | Claude Code (phiên chính) khi người dùng gõ lệnh | Người giữ kit; đổi thì cập nhật `pipeline-security-web-api.md` cùng commit (C-31) |
| `qa-orchestrator-performance-k6.md` | Lệnh `/qa-orchestrator <feature> [--from=<bước>]` của topic performance-k6: bảng bước, cổng pre-flight, kiểm đích trước mỗi bước gửi request, ca đối chứng trước baseline, khuôn trạng thái, lệnh chạy và bảng SLO | Người dùng đưa yêu cầu đo hiệu năng; bắt đầu hay chạy tiếp một feature | Claude Code (phiên chính) khi người dùng gõ lệnh | Người giữ kit; đổi thì cập nhật `pipeline-performance-k6.md` cùng commit (C-31) |
| `qa-orchestrator-database-sql.md` | Lệnh `/qa-orchestrator <feature> [--from=<bước>]` của topic database-sql: bảng bước, kiểm đích trước mọi kết nối, ba nhãn cổng do `run_tests.py --official` kiểm, baseline lệch thì tạm dừng, khuôn trạng thái, lệnh nạp bản chụp, chạy, RTM | Người dùng đưa yêu cầu kiểm thử cơ sở dữ liệu; bắt đầu hay chạy tiếp một feature | Claude Code (phiên chính) khi người dùng gõ lệnh | Người giữ kit; đổi thì cập nhật `pipeline-database-sql.md` cùng commit (C-31) |

## Liên hệ với thư mục khác

- Sau khi copy: đồ án chỉ có lệnh của topic mình, ở `.claude/commands/qa-orchestrator.md`; README này là `docs/qa-kit/readme-commands.md`. Orchestrator là lệnh, không phải file agent.
- Gọi các agent ở `agents/` (sau khi copy: `.claude/agents/`) theo bảng vai và thẻ bước ở `pipeline-<topic>.md` mục 3, 4.
- Đọc `docs/qa-kit/pipeline-<topic>.md` (thẻ bước, bảng cổng mục 5.1, bảng chạy tiếp mục 8.2, test lại mục 9, hoàn tất mục 10) và `docs/qa-kit/pipeline-principles-core.md` (giao thức mục 12, luật soát, trạng thái, tạm dừng).
- Ghi `.qa-state.json` (không commit), câu trả lời HITL và mốc cổng (`Chốt HITL #0` ở `intake.md`, `Chốt HITL #1` ở `q-and-a.md`, mục "Quyết định HITL #3" ở `triage.md`), `session-notes.md` trước khi nén ngữ cảnh, RTM bằng script của topic; trình danh sách commit cho người dùng (C-35).
- Khi lệch với `pipeline-<topic>.md` hay `rules-*`: file đó thắng, sửa lệnh này cùng commit (thứ tự hiệu lực ở `rules-core.md` mục 1).
- Sơ đồ bước và agent: `readme-agents.md` (README của `agents/`); sơ đồ đầy đủ: `pipeline-<topic>.md` mục 2.

## Nguồn

- Bảng file: phần mở đầu và các mục của lệnh của topic (kit v0.2, cụm 8-0).
- Một lệnh mỏng mỗi topic, đổi tên khi copy: quyết định chủ kit 24; hướng dẫn PM v0.2 mục 3.2. Quy ước README và tên khi copy: quyết định chủ kit 22.
