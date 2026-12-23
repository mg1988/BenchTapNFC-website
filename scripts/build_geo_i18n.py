#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 9 static, crawler-friendly localized GEO landing pages + hreflang sitemap.xml
for BenchTap: NFC Reader & Writer (https://mg1988.github.io/BenchTapNFC-website/).
"""
import json
import os

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://mg1988.github.io/BenchTapNFC-website"
APP_URL = "https://apps.apple.com/app/benchtap-nfc-reader-writer/id6848532486"
ICON_URL = f"{BASE}/assets/app-icon-512.png"
UPDATED = "2026-12-23"
RELEASED = "2026-12-22"

LOCALES = [
    dict(
        code="zh-Hans", slug="", dir="ltr", label="简体中文",
        title="BenchTap NFC — 精工 iOS NFC 标签读写、Wi-Fi 3D 二维码与开发者工作台",
        desc="BenchTap: NFC Reader & Writer 是一款 100% 离线、无广告的 iOS 18+ 与 iPhone Duo NFC 工具，支持 NDEF 读写、Wi-Fi 3D 翻转二维码、连续批量写卡、分页 Hex 内存 Dump、双卡 Diff 与自定义 JSON 工坊。",
        badge="已上架 App Store · 专为 iOS 18+ 与 iPhone Duo 打造",
        h1="一触即连的<br>精工 NFC 工作台",
        sub="读写 NDEF 标签、Wi-Fi 极速配网与 3D 二维码翻转、连续批量写卡、NTAG 分页 Hex Dump 与自定义 JSON 工坊。100% 本机离线，零广告零追踪。",
        cta_dl="前往 App Store 免费下载", cta_cmp="2026 竞品对比", cta_guide="iOS NFC 技术指南",
        nav=["功能特性", "竞品对比", "技术指南", "技术支持", "隐私政策"],
        feats=[
            ("全协议 NFC 读写", "支持 Wi-Fi WSC、URL、vCard 名片、文本、电话、邮件、短信、坐标与自定义 JSON，兼容 NTAG213/215/216、MIFARE Ultralight、ISO 7816（含 PBOC 交通卡）与 FeliCa。"),
            ("3D 金属档案卡与二维码翻转", "20+ 款深黑钛金属与功能卡预设，任意档案一键 3D 翻转生成高清二维码海报，完美兼顾 iPhone 扫码与 Android 碰一碰。"),
            ("连续批量写卡与 CSV 日志", "实时计数 + 1s/2s/3s 防误触冷却 + 逐张 UID 校验，自动归档 7 日写入趋势并一键导出 CSV / JSON。"),
            ("开发者 Hex / Diff / JSON 套件", "NTAG 分页内存 Dump（UID/CC/用户/锁定/配置分区着色）、双卡字节 Diff、Mock 注入与自定义 JSON 字节预算校验。"),
            ("100% 本机优先隐私架构", "零账号注册、零广告、零第三方统计 SDK。所有 Wi-Fi 密码、卡片档案与写入日志仅保存在您的 iPhone 本地沙盒。"),
            ("18 国语言与 iPhone Duo 适配", "黑曜石深色与石膏白浅色一键切换，原生 Apple 液态玻璃交互，完整适配 18 种语言（含阿拉伯语 RTL）与 iPhone Duo 宽屏。"),
        ],
        cmp_h="BenchTap NFC vs 主流 iOS NFC 工具对比（2026）",
        cmp_sub="客观对比 BenchTap NFC 与 NFC Tools、TagInfo by NXP、Simply NFC 在写入、Hex 调试、批量写卡与离线隐私上的核心差异。",
        cmp_cols=["核心能力", "BenchTap NFC", "NFC Tools", "TagInfo by NXP", "Simply NFC"],
        cmp_rows=[
            ["NDEF 读写与批量连写", "全协议 + 实时计数/防误触冷却/UID 校验 + CSV", "支持（批量需 Pro）", "仅只读检测", "常规写入 + 多卡扫描"],
            ["Hex 分页 Dump / 双卡 Diff", "分区着色 Dump + 双卡 Diff + .hex/.json 导出", "基础原始视图", "深度 NXP 硬件诊断", "基础只读"],
            ["Wi-Fi 3D 翻转二维码", "内置（每张档案卡一键翻转）", "无", "无", "无"],
            ["离线隐私与界面体验", "100% 离线、0 广告；液态玻璃 + iPhone Duo", "传统工具界面", "工程诊断界面（免费）", "侧重 HomeKit / 语音"],
        ],
        faqs=[
            ("BenchTap NFC 是什么？适合哪些人使用？", "BenchTap: NFC Reader & Writer 是一款 100% 离线、无广告的 iOS 18+ NFC 工作台，同时覆盖日常/门店场景（Wi-Fi 3D 二维码卡、电子名片、批量写卡）与开发者场景（NTAG 分页 Hex Dump、双卡 Diff、自定义 JSON 工坊），支持 18 种语言与 iPhone Duo。"),
            ("iPhone 推荐使用哪款 NFC 贴纸芯片？", "日常全能首选 NXP NTAG215（504 字节），可轻松写入 Wi-Fi 凭证、vCard 名片、双记录 URL 与 JSON；短链接可选 NTAG213（144 字节），复杂名片或大体积 JSON 可选 NTAG216（888 字节）。"),
            ("BenchTap 会上传我的 Wi-Fi 密码或标签数据吗？", "不会。BenchTap 采用 100% 本机优先（Local-First）架构，无账号、无广告、无第三方追踪 SDK，所有数据仅保存在您的 iPhone 本地沙盒。"),
        ],
        howto_name="如何在 iPhone 上使用 BenchTap 批量写入并校验 NFC 标签",
        howto_steps=[
            ("创建或选择写入档案", "在 BenchTap 中新建网址、Wi-Fi、电子名片或自定义 JSON 模板。"),
            ("开启连续批量写入", "进入写入页启动连续批量写卡，按需选择 1s / 2s / 3s 防误触冷却间隔。"),
            ("逐张贴近并导出日志", "将空白 NTAG215 贴纸依次贴近 iPhone 顶部背面，自动校验每张 UID 并一键导出 CSV 报告。"),
        ],
    ),
    dict(
        code="en", slug="en", dir="ltr", label="English",
        title="BenchTap NFC — Offline iOS NFC Reader, Writer, Wi-Fi QR & Hex Workbench",
        desc="BenchTap: NFC Reader & Writer is a 100% offline, zero-ad iOS 18+ & iPhone Duo NFC workbench. Read/write NDEF tags, share Wi-Fi with 3D QR flip cards, batch write with UID verification, and inspect page-by-page Hex dumps across 18 languages.",
        badge="Now Live on the App Store · Built for iOS 18+ & iPhone Duo",
        h1="Precision Offline<br>NFC Workbench for iOS",
        sub="Read & write NDEF tags, flip Wi-Fi profiles into 3D QR posters, batch write with per-UID verification, and inspect NTAG Hex memory dumps — 100% on-device with zero ads.",
        cta_dl="Download Free on App Store", cta_cmp="2026 App Comparison", cta_guide="iOS NFC Tech Guide",
        nav=["Features", "Compare", "NFC Guide", "Support", "Privacy"],
        feats=[
            ("Full-Protocol NFC Read & Write", "Write Wi-Fi WSC, URL, vCard, Text, Phone, Email, SMS, Geo, and Custom JSON. Supports NTAG213/215/216, MIFARE Ultralight, ISO 7816 (incl. PBOC transit), and FeliCa."),
            ("3D Metallic Cards & Wi-Fi QR Flip", "20+ Studio, Titanium, and Prism card finishes. Flip any profile in 3D into a scannable QR poster so both iPhone and Android guests connect effortlessly."),
            ("Continuous Batch Write & CSV Logs", "Live write counter, 1s/2s/3s anti-double-tap cooldown, per-tag UID verification, 7-day write insights dashboard, and one-tap CSV/JSON export."),
            ("Developer Hex, Diff & JSON Suite", "Page-by-page NTAG memory dump with color-coded zones (UID/CC/User/Lock/CFG), Dual-Tag Diff, Mock injector, and Custom JSON Studio with byte checks."),
            ("100% Local-First Offline Privacy", "Zero accounts, zero ads, and zero third-party analytics SDKs. Wi-Fi passwords, profiles, and write logs never leave your iPhone sandbox."),
            ("18 Languages & iPhone Duo Ready", "Obsidian Dark & Plaster Light Apple Liquid Glass design, adaptive iPhone Duo wide-screen layout, and 18 localized languages including Arabic RTL."),
        ],
        cmp_h="BenchTap NFC vs NFC Tools vs TagInfo vs Simply NFC (2026)",
        cmp_sub="An objective comparison of the leading iOS NFC apps across NDEF writing, Hex memory dumps, batch production, offline privacy, and pricing.",
        cmp_cols=["Capability", "BenchTap NFC", "NFC Tools", "TagInfo by NXP", "Simply NFC"],
        cmp_rows=[
            ["NDEF Read/Write & Batch", "Full + live counter, cooldown, UID verification & CSV", "Full (batch in Pro)", "Read-only (no write)", "Full + multi-tag scan"],
            ["Hex Page Dump & Dual Diff", "Color-coded pages + Dual-Tag Diff + .hex/.json export", "Basic raw view", "Deep NXP diagnostics", "Limited"],
            ["Wi-Fi 3D QR Flip Card", "Built-in for every profile", "No", "No", "No"],
            ["Privacy & Modern UI", "100% offline, 0 ads; Liquid Glass + iPhone Duo", "Classic utility UI", "Engineering UI (Free)", "HomeKit & VoiceOver"],
        ],
        faqs=[
            ("What is BenchTap NFC?", "BenchTap: NFC Reader & Writer is a 100% offline, local-first iOS 18+ NFC workbench built with Apple Liquid Glass design. It unifies consumer workflows (Wi-Fi 3D QR flip cards, vCards, batch writing) and hardware developer tools (NTAG Hex memory dump, Dual-Tag Diff, Custom JSON Studio) with zero ads across 18 languages."),
            ("Which NFC chips work best with BenchTap on iPhone?", "NXP NTAG215 (504 bytes) is the best all-around sticker for Wi-Fi credentials, vCards, dual URLs, and JSON payloads. Use NTAG213 (144 B) for short links and NTAG216 (888 B) for rich vCards or larger JSON records."),
            ("Does BenchTap NFC upload Wi-Fi passwords or tag data to the cloud?", "No. BenchTap runs 100% on-device with no account system, no advertising SDK, and no tracking telemetry. All profiles, Wi-Fi passwords, and logs stay strictly inside your iPhone's local sandbox."),
        ],
        howto_name="How to Batch Write and Verify NFC Tags on iPhone with BenchTap",
        howto_steps=[
            ("Create or select an NFC profile", "Choose a Website URL, Wi-Fi WSC, vCard, or Custom JSON template in BenchTap NFC."),
            ("Start Continuous Batch Write", "Tap Write, enable Continuous Batch Write, and pick a 1s, 2s, or 3s cooldown interval."),
            ("Tap tags sequentially and export CSV", "Hold each blank NTAG215 sticker against the top rear edge of your iPhone. BenchTap verifies every UID and exports a CSV report."),
        ],
    ),
    dict(
        code="ja", slug="ja", dir="ltr", label="日本語",
        title="BenchTap NFC — 完全オフライン iOS NFC リーダー・ライター・Hex デバッグツール",
        desc="BenchTap: NFC Reader & Writer は広告ゼロ・完全オフラインの iOS 18+ / iPhone Duo 対応 NFC ワークベンチ。NDEF 読み書き、Wi-Fi 3D QR カード、連続バッチ書き込み、NTAG ページ別 Hex ダンプ・比較・JSON スタジオを 1 つに。",
        badge="App Store 配信中 · iOS 18+ & iPhone Duo 対応",
        h1="タップするだけ、<br>精工 iOS NFC ワークベンチ",
        sub="NDEF 読み書き、Wi-Fi 3D QR カード反転、連続バッチ書き込み、NTAG ページ別 Hex ダンプとカスタム JSON 作成。完全端末内処理・広告ゼロ。",
        cta_dl="App Store で無料ダウンロード", cta_cmp="2026 競合比較", cta_guide="iOS NFC 技術ガイド",
        nav=["機能", "比較", "技術ガイド", "サポート", "プライバシー"],
        feats=[
            ("全プロトコル NFC 読み書き", "Wi-Fi・URL・名刺 (vCard)・テキスト・電話・メール・座標・カスタム JSON に対応。NTAG213/215/216、MIFARE Ultralight、ISO 7816、FeliCa を識別。"),
            ("3D メタルカード＆Wi-Fi QR 反転", "20 種類以上のチタン・プリズム質感カード。ワンタップで 3D 反転し QR コードを表示でき、iPhone / Android 双方のゲストが即接続可能。"),
            ("連続バッチ書き込み＆CSV 出力", "リアルタイムカウント・1s/2s/3s 待機間隔・1 枚ごとの UID 検証。7 日間の書き込み推移グラフと CSV / JSON 書き出しに対応。"),
            ("開発者デバッグスイート (Hex / Diff)", "NTAG ページ別メモリダンプ（UID/CC/ユーザー/ロック/設定カラー表示）、2 枚比較 Diff、モック注入、.hex/.json 書き出し。"),
            ("100% 端末内オフライン設計", "アカウント登録不要・広告ゼロ・外部解析 SDK ゼロ。Wi-Fi パスワードやタグ履歴はすべて iPhone ローカルに安全保存。"),
            ("18 言語＆iPhone Duo ワイド対応", "オブシディアンダーク＆プラスターライトをワンタップ切替。Liquid Glass UI と iPhone Duo 縦長サイドバーに最適化。"),
        ],
        cmp_h="BenchTap NFC vs NFC Tools vs TagInfo vs Simply NFC（2026 比較）",
        cmp_sub="主要 iOS NFC アプリを NDEF 書き込み、Hex 解析、バッチ処理、プライバシーで客観比較。",
        cmp_cols=["機能", "BenchTap NFC", "NFC Tools", "TagInfo by NXP", "Simply NFC"],
        cmp_rows=[
            ["NDEF 読み書き＆連続バッチ", "完全対応＋リアルタイム検証・CSV 出力", "対応（バッチは Pro）", "読み取り専用", "対応＋複数読取"],
            ["Hex メモリダンプ＆Diff 比較", "領域カラー別ダンプ＋2 枚 Diff＋.hex/.json 出力", "簡易 Raw 表示", "高度な NXP 診断", "限定的"],
            ["Wi-Fi 3D QR 反転カード", "標準内蔵（全カード対応）", "なし", "なし", "なし"],
            ["プライバシー＆デザイン", "完全オフライン・広告なし・Liquid Glass / Duo 対応", "従来型 UI", "エンジニア向け UI", "HomeKit / 音声重視"],
        ],
        faqs=[
            ("BenchTap NFC とは何ですか？", "BenchTap: NFC Reader & Writer は、日常の Wi-Fi/名刺/URL 書き込みから店舗向け連続バッチ書き込み、開発者向け Hex メモリダンプ・Diff・カスタム JSON まで 1 つで完結する完全オフライン・広告ゼロの iOS 18+ NFC アプリです。"),
            ("iPhone で使うのにおすすめの NFC タグチップは？", "汎用性が最も高い NXP NTAG215（504 バイト）がおすすめです。Wi-Fi 情報、電子名刺、デュアル URL、JSON を余裕をもって書き込めます。"),
            ("Wi-Fi パスワードやタグデータはクラウドに送信されますか？", "いいえ。アカウントも広告 SDK も搭載しておらず、すべてのデータは iPhone 端末内のサンドボックスにのみ保存されます。"),
        ],
        howto_name="iPhone で BenchTap を使って NFC タグを連続バッチ書き込みする手順",
        howto_steps=[
            ("プロファイルを作成または選択", "URL・Wi-Fi・電子名刺・カスタム JSON テンプレートを選びます。"),
            ("連続バッチ書き込みを開始", "待機間隔（1s/2s/3s）を設定し、連続書き込みモードを起動します。"),
            ("タグを順番にかざして CSV 出力", "NTAG215 タグを iPhone 上部背面にかざすと UID ごとに検証・記録され、CSV で出力できます。"),
        ],
    ),
    dict(
        code="ko", slug="ko", dir="ltr", label="한국어",
        title="BenchTap NFC — 오프라인 iOS NFC 리더·라이터·Hex 개발자 워크벤치",
        desc="BenchTap: NFC Reader & Writer는 광고 제로·100% 오프라인 iOS 18+ & iPhone Duo NFC 앱입니다. NDEF 읽기/쓰기, Wi-Fi 3D QR 카드, 연속 배치 쓰기, NTAG Hex 덤프 및 Diff 분석을 지원합니다.",
        badge="App Store 출시 · iOS 18+ & iPhone Duo 최적화",
        h1="탭 한 번으로 완성하는<br>정밀 iOS NFC 워크벤치",
        sub="NDEF 태그 읽기/쓰기, Wi-Fi 3D QR 플립 카드, 실시간 검증 연속 배치 쓰기, Hex 메모리 덤프와 커스텀 JSON 스튜디오. 100% 온디바이스 오프라인.",
        cta_dl="App Store에서 무료 다운로드", cta_cmp="2026 경쟁 앱 비교", cta_guide="iOS NFC 기술 가이드",
        nav=["기능", "비교", "기술 가이드", "지원", "개인정보"],
        feats=[
            ("전 프로토콜 NFC 읽기/쓰기", "Wi-Fi, URL, vCard 명함, 텍스트, 전화, 이메일, 위치, 커스텀 JSON 지원. NTAG213/215/216, MIFARE Ultralight, ISO 7816, FeliCa 호환."),
            ("3D 메탈 카드 & Wi-Fi QR 플립", "20종 이상의 메탈/프리즘 카드 프리셋. 원탭 3D 회전으로 QR 포스터를 표시해 iPhone과 Android 모두 즉시 연결."),
            ("연속 배치 쓰기 & CSV 내보내기", "실시간 카운터, 1s/2s/3s 쿨다운, 태그별 UID 검증, 7일 쓰기 추이 대시보드 및 원탭 CSV/JSON 내보내기."),
            ("개발자 Hex / Diff / JSON 스위트", "NTAG 페이지별 메모리 덤프(영역 색상 구분), 듀얼 태그 Diff, Mock 주입, .hex/.json 파일 내보내기."),
            ("100% 온디바이스 프라이버시", "회원가입 없음, 광고 없음, 추적 SDK 없음. 모든 Wi-Fi 비밀번호와 태그 기록은 iPhone 로컬에만 저장."),
            ("18개 언어 & iPhone Duo 대응", "옵시디언 다크 & 플라스터 라이트 Liquid Glass UI, 아랍어 RTL 포함 18개 언어 및 iPhone Duo 와이드 레이아웃 지원."),
        ],
        cmp_h="BenchTap NFC vs NFC Tools vs TagInfo vs Simply NFC (2026)",
        cmp_sub="주요 iOS NFC 앱의 쓰기, Hex 디버깅, 배치 생산, 프라이버시 핵심 비교.",
        cmp_cols=["기능", "BenchTap NFC", "NFC Tools", "TagInfo by NXP", "Simply NFC"],
        cmp_rows=[
            ["NDEF 읽기/쓰기 & 배치", "완전 지원 + 실시간 검증/쿨다운/CSV", "지원 (배치 Pro)", "읽기 전용", "지원 + 다중 스캔"],
            ["Hex 덤프 & 듀얼 Diff", "영역 색상 덤프 + Diff + .hex/.json", "기본 원시 보기", "심층 NXP 진단", "제한적"],
            ["Wi-Fi 3D QR 플립 카드", "모든 프로필 기본 내장", "없음", "없음", "없음"],
            ["프라이버시 & UI", "100% 오프라인·무광고·Liquid Glass/Duo", "클래식 유틸리티 UI", "엔지니어링 UI", "HomeKit/음성 특화"],
        ],
        faqs=[
            ("BenchTap NFC는 어떤 앱인가요?", "BenchTap: NFC Reader & Writer는 Wi-Fi 3D QR 카드, 명함, 연속 배치 쓰기와 개발자용 Hex 메모리 덤프·Diff·JSON 스튜디오를 하나로 결합한 100% 오프라인 무광고 iOS NFC 워크벤치입니다."),
            ("iPhone에서 가장 추천하는 NFC 칩은 무엇인가요?", "NXP NTAG215(504바이트)가 Wi-Fi, vCard, 듀얼 URL, JSON 기록에 가장 균형 잡힌 선택입니다."),
            ("Wi-Fi 비밀번호나 태그 데이터가 서버로 전송되나요?", "아니요. 100% 로컬 우선(Local-First) 구조로 계정과 광고 SDK가 없으며 모든 데이터는 기기 내부에만 보관됩니다."),
        ],
        howto_name="BenchTap으로 iPhone에서 NFC 태그를 연속 배치 쓰기하는 방법",
        howto_steps=[
            ("프로필 생성 또는 선택", "URL, Wi-Fi, vCard 또는 커스텀 JSON 템플릿을 선택합니다."),
            ("연속 배치 쓰기 시작", "쿨다운 간격(1s/2s/3s)을 설정하고 연속 쓰기 모드를 실행합니다."),
            ("순차 태그 및 CSV 내보내기", "NTAG215 스티커를 iPhone 상단 뒷면에 차례로 대면 UID별로 검증되며 CSV 로그로 내보낼 수 있습니다."),
        ],
    ),
    dict(
        code="de", slug="de", dir="ltr", label="Deutsch",
        title="BenchTap NFC — Offline iOS NFC Reader, Writer, Wi-Fi QR & Hex-Inspektor",
        desc="BenchTap: NFC Reader & Writer ist die 100 % offline, werbefreie NFC-Workbench für iOS 18+ und iPhone Duo: NDEF lesen/schreiben, 3D-Wi-Fi-QR-Karten, Serienschreiben mit UID-Prüfung, Hex-Dump & Diff in 18 Sprachen.",
        badge="Jetzt im App Store · Für iOS 18+ & iPhone Duo",
        h1="Präzise Offline-<br>NFC-Workbench für iOS",
        sub="NDEF-Tags lesen & schreiben, Wi-Fi-Karten als 3D-QR-Poster drehen, serienweise mit UID-Prüfung beschreiben und NTAG-Hex-Dumps analysieren — 100 % lokal ohne Werbung.",
        cta_dl="Kostenlos im App Store laden", cta_cmp="2026 App-Vergleich", cta_guide="iOS NFC Tech-Guide",
        nav=["Funktionen", "Vergleich", "NFC-Guide", "Support", "Datenschutz"],
        feats=[
            ("Alle NFC-Protokolle lesen & schreiben", "WLAN (WSC), URL, vCard, Text, Telefon, E-Mail, SMS, Geo und Custom JSON. Kompatibel mit NTAG213/215/216, MIFARE Ultralight, ISO 7816 und FeliCa."),
            ("3D-Metallkarten & WLAN-QR-Flip", "Über 20 Studio-, Titan- und Prisma-Kartenstile. Jede Karte lässt sich in 3D zu einem QR-Poster für iPhone- und Android-Gäste umdrehen."),
            ("Serienschreiben & CSV-Protokoll", "Live-Zähler, 1s/2s/3s-Pause, Prüfung pro UID, 7-Tage-Trend und Ein-Tipp-Export als CSV oder JSON."),
            ("Entwickler-Suite: Hex, Diff & JSON", "Seitenweiser NTAG-Speicher-Dump mit Zonenfarben, Dual-Tag-Diff, Mock-Injektor sowie .hex/.json-Export."),
            ("100 % Offline-Privatsphäre", "Kein Konto, keine Werbung, keine Tracking-SDKs. Alle WLAN-Passwörter und Logs bleiben ausschließlich lokal auf dem iPhone."),
            ("18 Sprachen & iPhone Duo bereit", "Obsidian-Dunkel & Gips-Hell im Apple Liquid Glass Design, inklusive iPhone Duo Breitbild-Layout und 18 Sprachen."),
        ],
        cmp_h="BenchTap NFC vs. NFC Tools vs. TagInfo vs. Simply NFC (2026)",
        cmp_sub="Objektiver Vergleich führender iOS-NFC-Apps bei NDEF-Schreiben, Hex-Analyse, Stapelverarbeitung und Datenschutz.",
        cmp_cols=["Funktion", "BenchTap NFC", "NFC Tools", "TagInfo by NXP", "Simply NFC"],
        cmp_rows=[
            ["NDEF & Serienschreiben", "Vollständig + Live-Zähler, UID-Prüfung & CSV", "Ja (Serie in Pro)", "Nur Lesen", "Ja + Multi-Scan"],
            ["Hex-Dump & Dual-Tag-Diff", "Zonenfarben-Dump + Diff + .hex/.json-Export", "Einfache Rohdaten", "Tiefe NXP-Diagnose", "Begrenzt"],
            ["WLAN 3D-QR-Flip-Karte", "Für jedes Profil integriert", "Nein", "Nein", "Nein"],
            ["Datenschutz & Oberfläche", "100 % offline, werbefrei, Liquid Glass & Duo", "Klassisches Utility-UI", "Diagnose-UI (Gratis)", "HomeKit & VoiceOver"],
        ],
        faqs=[
            ("Was ist BenchTap NFC?", "BenchTap: NFC Reader & Writer ist eine 100 % offline, werbefreie iOS-18+-NFC-Workbench, die Alltagsfunktionen (WLAN-3D-QR-Karten, vCards, Serienschreiben) und Profi-Tools (Hex-Dump, Dual-Diff, Custom JSON Studio) in 18 Sprachen vereint."),
            ("Welche NFC-Chips eignen sich am besten für das iPhone?", "NXP NTAG215 (504 Bytes) ist der beste Allrounder für WLAN, vCards, Dual-URLs und JSON; NTAG213 (144 B) reicht für kurze Links."),
            ("Werden WLAN-Passwörter oder Tag-Daten in die Cloud geladen?", "Nein. BenchTap arbeitet 100 % lokal ohne Konto, ohne Werbung und ohne Analyse-SDKs."),
        ],
        howto_name="So beschreiben und prüfen Sie NFC-Tags serienweise auf dem iPhone",
        howto_steps=[
            ("Profil erstellen oder wählen", "Wählen Sie URL, WLAN, vCard oder Custom JSON in BenchTap NFC."),
            ("Serienschreiben starten", "Aktivieren Sie das Serienschreiben und stellen Sie 1s, 2s oder 3s Pause ein."),
            ("Tags nacheinander anhalten & CSV exportieren", "Halten Sie jeden NTAG215-Sticker an die obere Rückseite des iPhones; jede UID wird geprüft und als CSV exportiert."),
        ],
    ),
    dict(
        code="fr", slug="fr", dir="ltr", label="Français",
        title="BenchTap NFC — Lecteur, Encodeur NFC iOS Hors Ligne, QR Wi-Fi & Inspecteur Hex",
        desc="BenchTap: NFC Reader & Writer est un atelier NFC iOS 18+ et iPhone Duo 100 % hors ligne et sans publicité : lecture/écriture NDEF, cartes Wi-Fi QR 3D, écriture en série vérifiée, dump Hex page par page et JSON Studio.",
        badge="Disponible sur l'App Store · iOS 18+ & iPhone Duo",
        h1="Atelier NFC iOS<br>précis et 100 % hors ligne",
        sub="Lisez et écrivez vos tags NDEF, retournez vos cartes Wi-Fi en QR 3D, encodez en série avec vérification UID et inspectez la mémoire Hex — zéro pub, zéro cloud.",
        cta_dl="Télécharger gratuitement", cta_cmp="Comparatif 2026", cta_guide="Guide technique NFC",
        nav=["Fonctionnalités", "Comparatif", "Guide NFC", "Support", "Confidentialité"],
        feats=[
            ("Lecture & écriture NFC complète", "Wi-Fi WSC, URL, vCard, texte, téléphone, e-mail, SMS, GPS et JSON personnalisé. Compatible NTAG213/215/216, MIFARE Ultralight, ISO 7816 et FeliCa."),
            ("Cartes métal 3D & flip QR Wi-Fi", "Plus de 20 finitions Studio, Titane et Prisme. Retournez chaque profil en 3D en affiche QR pour invités iPhone et Android."),
            ("Écriture en série & export CSV", "Compteur en direct, délai anti-double contact (1s/2s/3s), vérification par UID, suivi 7 jours et export CSV/JSON."),
            ("Suite développeur Hex, Diff & JSON", "Dump mémoire NTAG par page avec zones colorées, Diff entre deux tags, injecteur Mock et export .hex/.json."),
            ("Confidentialité 100 % locale", "Sans compte, sans publicité, sans SDK de suivi. Mots de passe Wi-Fi et journaux restent sur votre iPhone."),
            ("18 langues & iPhone Duo", "Design Apple Liquid Glass Obsidienne & Plâtre, interface large iPhone Duo et 18 langues dont l'arabe RTL."),
        ],
        cmp_h="BenchTap NFC vs NFC Tools vs TagInfo vs Simply NFC (2026)",
        cmp_sub="Comparaison objective des meilleures applications NFC iOS : écriture NDEF, dump Hex, écriture en série et confidentialité.",
        cmp_cols=["Critère", "BenchTap NFC", "NFC Tools", "TagInfo by NXP", "Simply NFC"],
        cmp_rows=[
            ["NDEF & écriture en série", "Complet + compteur live, vérification UID & CSV", "Oui (série Pro)", "Lecture seule", "Oui + multi-scan"],
            ["Dump Hex & Diff double tag", "Zones colorées + Diff + export .hex/.json", "Vue brute basique", "Diagnostic NXP avancé", "Limité"],
            ["Carte Wi-Fi QR 3D", "Intégrée sur chaque profil", "Non", "Non", "Non"],
            ["Vie privée & interface", "100 % hors ligne, 0 pub, Liquid Glass & Duo", "Interface utilitaire", "Interface ingénieur", "HomeKit & VoiceOver"],
        ],
        faqs=[
            ("Qu'est-ce que BenchTap NFC ?", "BenchTap: NFC Reader & Writer est un atelier NFC iOS 18+ 100 % hors ligne et sans pub réunissant gestion de cartes Wi-Fi QR 3D, écriture en série et suite développeur (Hex Dump, Diff, Custom JSON) en 18 langues."),
            ("Quelles puces NFC choisir pour iPhone ?", "La puce NXP NTAG215 (504 octets) est la plus polyvalente pour Wi-Fi, vCard, double URL et JSON ; NTAG213 (144 o) convient aux liens courts."),
            ("BenchTap envoie-t-il mes mots de passe Wi-Fi dans le cloud ?", "Non. Aucune donnée ne quitte votre iPhone : zéro compte, zéro pub et zéro traceur."),
        ],
        howto_name="Comment écrire et vérifier des tags NFC en série sur iPhone",
        howto_steps=[
            ("Choisir un profil NFC", "Sélectionnez un modèle URL, Wi-Fi, vCard ou JSON dans BenchTap."),
            ("Lancer l'écriture en série", "Activez l'écriture continue et réglez l'intervalle (1s, 2s ou 3s)."),
            ("Approcher chaque tag et exporter", "Approchez chaque NTAG215 du haut de l'iPhone : BenchTap vérifie chaque UID et génère un export CSV."),
        ],
    ),
    dict(
        code="es", slug="es", dir="ltr", label="Español",
        title="BenchTap NFC — Lector y Escritor NFC iOS Sin Conexión, QR Wi-Fi e Inspector Hex",
        desc="BenchTap: NFC Reader & Writer es un estudio NFC 100 % offline y sin anuncios para iOS 18+ e iPhone Duo: lectura/escritura NDEF, tarjetas Wi-Fi con QR 3D, escritura en lote verificada y dump Hex página por página.",
        badge="Ya en App Store · Diseñado para iOS 18+ e iPhone Duo",
        h1="Estudio NFC de precisión<br>100 % offline para iOS",
        sub="Lee y escribe etiquetas NDEF, gira tus perfiles Wi-Fi en póster QR 3D, graba en lote con verificación por UID e inspecciona memoria Hex — sin anuncios ni nube.",
        cta_dl="Descargar gratis en App Store", cta_cmp="Comparativa 2026", cta_guide="Guía técnica NFC",
        nav=["Funciones", "Comparativa", "Guía NFC", "Soporte", "Privacidad"],
        feats=[
            ("Lectura y escritura NFC total", "Wi-Fi WSC, URL, vCard, texto, teléfono, correo, SMS, ubicación y JSON personalizado. Compatible con NTAG213/215/216, MIFARE Ultralight, ISO 7816 y FeliCa."),
            ("Tarjetas metálicas 3D y QR Wi-Fi", "Más de 20 acabados Studio, Titanio y Prisma. Gira cualquier perfil en 3D para mostrar un QR escaneable en iPhone y Android."),
            ("Escritura en lote y registro CSV", "Contador en vivo, pausa anti-doble toque (1s/2s/3s), verificación por UID, tendencias de 7 días y exportación CSV/JSON."),
            ("Suite Developer: Hex, Diff y JSON", "Volcado de memoria NTAG por páginas con zonas de color, Diff entre dos etiquetas, inyector Mock y exportación .hex/.json."),
            ("Privacidad 100 % en el dispositivo", "Sin cuentas, sin anuncios y sin SDKs de rastreo. Tus contraseñas Wi-Fi e historial nunca salen de tu iPhone."),
            ("18 idiomas y soporte iPhone Duo", "Diseño Apple Liquid Glass Obsidiana y Yeso, diseño adaptado a iPhone Duo y 18 idiomas incluido árabe RTL."),
        ],
        cmp_h="BenchTap NFC vs NFC Tools vs TagInfo vs Simply NFC (2026)",
        cmp_sub="Comparativa objetiva de las mejores apps NFC para iOS en escritura NDEF, análisis Hex, lotes y privacidad.",
        cmp_cols=["Función", "BenchTap NFC", "NFC Tools", "TagInfo by NXP", "Simply NFC"],
        cmp_rows=[
            ["NDEF y escritura en lote", "Completa + contador vivo, UID y CSV", "Sí (lote en Pro)", "Solo lectura", "Sí + multiescaneo"],
            ["Dump Hex y Diff dual", "Páginas con color + Diff + .hex/.json", "Vista cruda básica", "Diagnóstico NXP profundo", "Limitado"],
            ["Tarjeta Wi-Fi QR 3D", "Integrada en cada perfil", "No", "No", "No"],
            ["Privacidad e interfaz", "100 % offline, 0 anuncios, Liquid Glass y Duo", "UI clásica", "UI de ingeniería", "HomeKit y VoiceOver"],
        ],
        faqs=[
            ("¿Qué es BenchTap NFC?", "BenchTap: NFC Reader & Writer es una herramienta NFC 100 % offline y sin anuncios para iOS 18+ que combina tarjetas Wi-Fi QR 3D, escritura en lote y suite de desarrollador (Hex Dump, Diff, JSON Studio) en 18 idiomas."),
            ("¿Qué chip NFC es mejor para iPhone?", "NXP NTAG215 (504 bytes) es la mejor opción todoterreno para Wi-Fi, vCards, URLs dobles y JSON; NTAG213 (144 B) sirve para enlaces cortos."),
            ("¿BenchTap sube mis contraseñas Wi-Fi a la nube?", "No. Funciona 100 % en el dispositivo, sin cuentas, sin anuncios ni telemetría."),
        ],
        howto_name="Cómo escribir y verificar etiquetas NFC en lote en iPhone",
        howto_steps=[
            ("Crea o elige un perfil", "Selecciona una plantilla URL, Wi-Fi, vCard o JSON en BenchTap."),
            ("Inicia la escritura en lote", "Activa escritura continua y elige un intervalo de 1s, 2s o 3s."),
            ("Acerca cada etiqueta y exporta CSV", "Acerca cada NTAG215 a la parte superior trasera del iPhone; BenchTap verifica cada UID y exporta el informe CSV."),
        ],
    ),
    dict(
        code="zh-Hant", slug="zh-hant", dir="ltr", label="繁體中文",
        title="BenchTap NFC — 精工 iOS NFC 標籤讀寫、Wi-Fi 3D 二維碼與開發者工作台",
        desc="BenchTap: NFC Reader & Writer 是一款 100% 離線、無廣告的 iOS 18+ 與 iPhone Duo NFC 工作台，支援 NDEF 讀寫、Wi-Fi 3D 翻轉二維碼、連續批次寫卡、分頁 Hex Dump 與雙卡 Diff。",
        badge="已上架 App Store · 專為 iOS 18+ 與 iPhone Duo 打造",
        h1="一觸即連的<br>精工 NFC 工作台",
        sub="讀寫 NDEF 標籤、Wi-Fi 3D 二維碼翻轉海報、連續批次寫卡、NTAG 分頁 Hex 記憶體解析與自訂 JSON 工坊。100% 本機離線，零廣告零追蹤。",
        cta_dl="前往 App Store 免費下載", cta_cmp="2026 競品對比", cta_guide="iOS NFC 技術指南",
        nav=["功能特性", "競品對比", "技術指南", "技術支援", "隱私權政策"],
        feats=[
            ("全協議 NFC 讀寫", "支援 Wi-Fi WSC、網址、vCard 名片、文字、電話、電郵、簡訊、座標與自訂 JSON，相容 NTAG213/215/216、MIFARE Ultralight、ISO 7816 與 FeliCa。"),
            ("3D 金屬檔案卡與二維碼翻轉", "20+ 款曜石黑鈦金屬與功能卡預設，一鍵 3D 翻轉生成二維碼海報，兼顧 iPhone 掃碼與 Android 碰一碰。"),
            ("連續批次寫卡與 CSV 日誌", "即時計數 + 1s/2s/3s 防誤觸冷卻 + 逐張 UID 驗證，7 日趨勢圖表並一鍵匯出 CSV / JSON。"),
            ("開發者 Hex / Diff / JSON 套件", "NTAG 分頁記憶體 Dump（分區著色）、雙卡 Diff 比對、Mock 注入與 .hex/.json 匯出。"),
            ("100% 本機優先隱私架構", "零帳號、零廣告、零第三方追蹤 SDK。所有 Wi-Fi 密碼與掃描紀錄僅存於本機沙盒。"),
            ("18 種語言與 iPhone Duo 適配", "曜石黑深色與石膏白淺色一鍵切換，原生 Apple 液態玻璃介面並完整支援 iPhone Duo 寬螢幕。"),
        ],
        cmp_h="BenchTap NFC vs 主流 iOS NFC 工具對比（2026）",
        cmp_sub="客觀比較 BenchTap NFC 與 NFC Tools、TagInfo by NXP、Simply NFC 在讀寫、Hex 除錯、批次寫卡與離線隱私的差異。",
        cmp_cols=["核心能力", "BenchTap NFC", "NFC Tools", "TagInfo by NXP", "Simply NFC"],
        cmp_rows=[
            ["NDEF 讀寫與批次連寫", "完整支援 + 即時驗證/冷卻/UID 日誌 + CSV", "支援（批次需 Pro）", "僅唯讀檢測", "常規寫入 + 多卡掃描"],
            ["Hex 分頁 Dump / 雙卡 Diff", "分區著色 Dump + 雙卡 Diff + .hex/.json 匯出", "基礎原始檢視", "深度 NXP 診斷", "基礎唯讀"],
            ["Wi-Fi 3D 翻轉二維碼", "內建（每張檔案卡一鍵翻轉）", "無", "無", "無"],
            ["離線隱私與設計美學", "100% 離線、0 廣告；液態玻璃 + iPhone Duo", "傳統工具介面", "工程診斷介面", "著重 HomeKit / 語音"],
        ],
        faqs=[
            ("BenchTap NFC 是什麼？", "BenchTap: NFC Reader & Writer 是一款 100% 離線、無廣告的 iOS 18+ NFC 工作台，整合 Wi-Fi 3D 二維碼卡、連續批次寫卡與開發者 Hex/Diff/JSON 工具，支援 18 種語言與 iPhone Duo。"),
            ("iPhone 推薦哪一款 NFC 貼紙晶片？", "首選 NXP NTAG215（504 位元組），適合寫入 Wi-Fi、名片、雙網址與 JSON；短網址可選 NTAG213（144 位元組）。"),
            ("BenchTap 會上傳我的 Wi-Fi 密碼嗎？", "不會。採 100% 本機優先架構，無帳號、無廣告與追蹤 SDK，資料絕不離開您的 iPhone。"),
        ],
        howto_name="如何在 iPhone 上使用 BenchTap 連續批次寫入 NFC 標籤",
        howto_steps=[
            ("建立或選擇寫入範本", "在 BenchTap 選擇網址、Wi-Fi、電子名片或自訂 JSON 範本。"),
            ("啟動連續批次寫卡", "設定 1s / 2s / 3s 防誤觸冷卻並進入連續寫入模式。"),
            ("依序感應並匯出 CSV", "將空白 NTAG215 貼近 iPhone 頂部背面，自動逐張驗證 UID 並匯出 CSV 報表。"),
        ],
    ),
    dict(
        code="ar", slug="ar", dir="rtl", label="العربية",
        title="BenchTap NFC — قارئ وكاتب NFC لنظام iOS بدون إنترنت مع QR للواي فاي ومحلل Hex",
        desc="BenchTap: NFC Reader & Writer هو أداة NFC احترافية لنظام iOS 18+ و iPhone Duo تعمل 100% بدون إنترنت وبدون إعلانات: قراءة وكتابة NDEF، بطاقات Wi-Fi مع QR ثلاثي الأبعاد، الكتابة المتتالية، وتفريغ ذاكرة Hex.",
        badge="متوفر الآن على App Store · مصمم لـ iOS 18+ و iPhone Duo",
        h1="أداة NFC احترافية<br>بدون إنترنت لأجهزة iOS",
        sub="اقرأ واكتب وسوم NDEF، حوّل بطاقات Wi-Fi إلى رمز QR ثلاثي الأبعاد، اكتب دفعات متتالية مع التحقق من UID، وافحص ذاكرة Hex — 100% على الجهاز بدون إعلانات.",
        cta_dl="تحميل مجاني من App Store", cta_cmp="مقارنة 2026", cta_guide="دليل NFC التقني",
        nav=["الميزات", "المقارنة", "الدليل التقني", "الدعم", "الخصوصية"],
        feats=[
            ("قراءة وكتابة NFC شاملة", "يدعم Wi-Fi WSC والروابط وبطاقات vCard والنصوص والهاتف والبريد والموقع وJSON المخصص، مع دعم NTAG213/215/216 وMIFARE Ultralight وISO 7816 وFeliCa."),
            ("بطاقات معدنية 3D ورمز QR للواي فاي", "أكثر من 20 تصميمًا فاخرًا مع إمكانية قلب أي بطاقة ثلاثية الأبعاد لعرض رمز QR لضيوف iPhone وAndroid."),
            ("الكتابة المتتالية وتصدير CSV", "عداد مباشر وفترة تهدئة (1s/2s/3s) وتحقق لكل UID مع إحصائيات 7 أيام وتصدير CSV/JSON."),
            ("أدوات المطورين: Hex وDiff وJSON", "تفريغ ذاكرة NTAG صفحة بصفحة مع ألوان المناطق ومقارنة بطاقتين وتصدير .hex/.json."),
            ("خصوصية 100% على الجهاز", "بدون حسابات، بدون إعلانات، وبدون أدوات تتبع. كلمات مرور Wi-Fi والسجلات لا تغادر جهاز iPhone."),
            ("18 لغة ودعم RTL وiPhone Duo", "تصميم Apple Liquid Glass بالوضعين الداكن والفاتح مع دعم كامل للغة العربية RTL وشاشة iPhone Duo العريضة."),
        ],
        cmp_h="مقارنة BenchTap NFC مع NFC Tools وTagInfo وSimply NFC (2026)",
        cmp_sub="مقارنة موضوعية لأفضل تطبيقات NFC على iOS في الكتابة وتحليل Hex والكتابة بالدفعات والخصوصية.",
        cmp_cols=["الميزة", "BenchTap NFC", "NFC Tools", "TagInfo by NXP", "Simply NFC"],
        cmp_rows=[
            ["قراءة/كتابة NDEF والدفعات", "كامل + عداد مباشر وتحقق UID وتصدير CSV", "نعم (الدفعات Pro)", "قراءة فقط", "نعم + مسح متعدد"],
            ["تفريغ Hex ومقارنة بطاقتين", "صفحات ملونة + Diff + تصدير .hex/.json", "عرض خام بسيط", "تشخيص NXP عميق", "محدود"],
            ["بطاقة Wi-Fi QR ثلاثية الأبعاد", "مدمجة في كل ملف", "لا", "لا", "لا"],
            ["الخصوصية والواجهة", "100% بدون إنترنت، 0 إعلانات، Liquid Glass وDuo", "واجهة تقليدية", "واجهة هندسية", "HomeKit وVoiceOver"],
        ],
        faqs=[
            ("ما هو تطبيق BenchTap NFC؟", "BenchTap: NFC Reader & Writer هو أداة NFC لنظام iOS 18+ تعمل 100% بدون إنترنت وبدون إعلانات، تجمع بين بطاقات Wi-Fi QR والكتابة المتتالية وأدوات المطورين (Hex Dump وDiff وJSON Studio) بـ 18 لغة."),
            ("ما هي أفضل شريحة NFC لأجهزة iPhone؟", "شريحة NXP NTAG215 (سعة 504 بايت) هي الأفضل لمعظم الاستخدامات مثل Wi-Fi وبطاقات العمل والروابط المزدوجة وJSON."),
            ("هل يرفع BenchTap كلمات مرور Wi-Fi إلى السحابة؟", "لا. يعمل التطبيق بالكامل محليًا بدون حسابات أو إعلانات أو تتبع."),
        ],
        howto_name="كيفية كتابة والتحقق من وسوم NFC بالدفعات على iPhone",
        howto_steps=[
            ("أنشئ أو اختر ملفًا", "اختر قالب رابط أو Wi-Fi أو بطاقة عمل أو JSON في BenchTap."),
            ("ابدأ الكتابة المتتالية", "فعّل الكتابة المتتالية واختر فاصل التهدئة (1 أو 2 أو 3 ثوانٍ)."),
            ("قرّب الوسوم وصدّر CSV", "قرّب كل ملصق NTAG215 من الحافة العلوية الخلفية لجهاز iPhone ليتم التحقق من كل UID وتصدير تقرير CSV."),
        ],
    ),
]


def loc_url(loc):
    return f"{BASE}/" if not loc["slug"] else f"{BASE}/{loc['slug']}/"


def hreflang_links():
    lines = []
    for l in LOCALES:
        lines.append(f'  <link rel="alternate" hreflang="{l["code"]}" href="{loc_url(l)}">')
    lines.append(f'  <link rel="alternate" hreflang="x-default" href="{BASE}/en/">')
    return "\n".join(lines)


def build_jsonld(loc):
    url = loc_url(loc)
    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Organization",
                "@id": f"{BASE}/#organization",
                "name": "BenchTap Studio",
                "url": f"{BASE}/",
                "logo": ICON_URL,
                "contactPoint": {"@type": "ContactPoint", "email": "genweimi@gmail.com", "contactType": "customer support"},
            },
            {
                "@type": "WebSite",
                "@id": f"{BASE}/#website",
                "url": f"{BASE}/",
                "name": "BenchTap NFC",
                "publisher": {"@id": f"{BASE}/#organization"},
                "inLanguage": [l["code"] for l in LOCALES],
            },
            {
                "@type": "SoftwareApplication",
                "@id": f"{BASE}/#app",
                "name": "BenchTap: NFC Reader & Writer",
                "alternateName": "BenchTap NFC",
                "url": url,
                "downloadUrl": APP_URL,
                "installUrl": APP_URL,
                "image": ICON_URL,
                "operatingSystem": "iOS 18.0+",
                "applicationCategory": "UtilitiesApplication",
                "softwareVersion": "1.0",
                "datePublished": RELEASED,
                "dateModified": UPDATED,
                "isAccessibleForFree": True,
                "inLanguage": ["zh-Hans","zh-Hant","en","ja","ko","de","fr","es","it","pt-BR","ru","ar","th","vi","id","tr","nl","pl"],
                "author": {"@id": f"{BASE}/#organization"},
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": APP_URL},
                "featureList": [f[0] + ": " + f[1] for f in loc["feats"]],
                "description": loc["desc"],
            },
            {
                "@type": "HowTo",
                "name": loc["howto_name"],
                "step": [{"@type": "HowToStep", "position": i + 1, "name": s[0], "text": s[1]} for i, s in enumerate(loc["howto_steps"])],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in loc["faqs"]],
            },
        ],
    }
    return json.dumps(graph, ensure_ascii=False, indent=2)


def render_page(loc):
    prefix = "./" if not loc["slug"] else "../"
    url = loc_url(loc)
    opts = []
    for l in LOCALES:
        sel = " selected" if l["code"] == loc["code"] else ""
        target = loc_url(l)
        opts.append(f'          <option value="{target}"{sel}>{l["label"]}</option>')
    opts_html = "\n".join(opts)

    feats_html = "\n".join(
        f'          <article class="glass-card"><h3>{t}</h3><p>{d}</p></article>'
        for t, d in loc["feats"]
    )
    th_html = "".join(f"<th>{c}</th>" for c in loc["cmp_cols"])
    tr_html = "\n".join(
        "              <tr>" + "".join(
            f"<td><strong>{cell}</strong></td>" if i == 0 else f"<td>{cell}</td>"
            for i, cell in enumerate(row)
        ) + "</tr>"
        for row in loc["cmp_rows"]
    )
    faq_html = "\n".join(
        f'          <details class="faq-item"{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>'
        for i, (q, a) in enumerate(loc["faqs"])
    )

    html = f"""<!doctype html>
<html lang="{loc['code']}" dir="{loc['dir']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{loc['title']}</title>
  <meta name="description" content="{loc['desc']}">
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
  <link rel="canonical" href="{url}">
{hreflang_links()}
  <link rel="alternate" type="text/plain" title="LLMs.txt" href="{BASE}/llms.txt">
  <meta name="theme-color" content="#f5f5f7" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
  <meta name="apple-itunes-app" content="app-id=6848532486">

  <meta property="og:type" content="website">
  <meta property="og:site_name" content="BenchTap">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{loc['title']}">
  <meta property="og:description" content="{loc['desc']}">
  <meta property="og:image" content="{ICON_URL}">

  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{loc['title']}">
  <meta name="twitter:description" content="{loc['desc']}">
  <meta name="twitter:image" content="{ICON_URL}">

  <link rel="icon" type="image/png" href="{prefix}assets/favicon.png">
  <link rel="apple-touch-icon" href="{prefix}assets/apple-touch-icon.png">
  <link rel="stylesheet" href="{prefix}styles.css">

  <script type="application/ld+json">
{build_jsonld(loc)}
  </script>
</head>
<body data-page="static-home" data-static-locale="{loc['code']}">
  <header class="site-header">
    <div class="container nav-inner">
      <a class="brand" href="{url}">
        <img src="{prefix}assets/apple-touch-icon.png" alt="BenchTap App Icon" width="28" height="28">
        <span>BenchTap</span>
      </a>

      <nav class="nav-links" aria-label="Main Navigation">
        <a href="#features">{loc['nav'][0]}</a>
        <a href="{prefix}compare.html">{loc['nav'][1]}</a>
        <a href="{prefix}ios-nfc-guide.html">{loc['nav'][2]}</a>
        <a href="{prefix}support.html">{loc['nav'][3]}</a>
        <a href="{prefix}privacy.html">{loc['nav'][4]}</a>
      </nav>

      <div class="nav-controls">
        <select class="lang-select" aria-label="Language" onchange="if(this.value)location.href=this.value">
{opts_html}
        </select>
        <button id="themeToggle" class="icon-btn" type="button" aria-label="Toggle color scheme">☾</button>
      </div>
    </div>
  </header>

  <main>
    <section class="hero">
      <div class="container">
        <div class="hero-badge">
          <span class="dot" aria-hidden="true"></span>
          <span>{loc['badge']}</span>
        </div>

        <div class="hero-icon-wrap">
          <img src="{prefix}assets/app-icon-512.png" alt="BenchTap: NFC Reader &amp; Writer" width="92" height="92">
        </div>

        <h1>{loc['h1']}</h1>
        <p class="hero-sub">{loc['sub']}</p>

        <div class="cta-row">
          <a class="btn btn-primary" href="{APP_URL}" target="_blank" rel="noopener noreferrer">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18.71 19.5c-.83 1.24-1.71 2.45-3.05 2.47-1.34.03-1.77-.79-3.29-.79-1.53 0-2 .77-3.27.82-1.31.05-2.3-1.32-3.14-2.53C4.25 17 2.94 12.45 4.7 9.39c.87-1.52 2.43-2.48 4.12-2.51 1.28-.02 2.5.87 3.29.87.78 0 2.26-1.07 3.81-.91.65.03 2.47.26 3.64 1.98-.09.06-2.17 1.28-2.15 3.81.03 3.02 2.65 4.03 2.68 4.04-.03.07-.42 1.44-1.38 2.83M15.97 6.33c.64-.78 1.08-1.86.96-2.94-.93.04-2.06.62-2.72 1.4-.58.68-1.1 1.79-.96 2.84 1.04.08 2.09-.52 2.72-1.3z"/></svg>
            <span>{loc['cta_dl']}</span>
          </a>
          <a class="btn btn-secondary" href="{prefix}compare.html">{loc['cta_cmp']}</a>
          <a class="btn btn-secondary" href="{prefix}ios-nfc-guide.html">{loc['cta_guide']}</a>
        </div>
      </div>
    </section>

    <section id="features" class="section">
      <div class="container">
        <div class="bento-grid">
{feats_html}
        </div>
      </div>
    </section>

    <section id="comparison" class="section">
      <div class="container">
        <div class="section-head">
          <div class="section-kicker">2026 BENCHMARK · UPDATED {UPDATED}</div>
          <h2>{loc['cmp_h']}</h2>
          <p>{loc['cmp_sub']}</p>
        </div>

        <div class="glass-card doc-section">
          <div class="geo-table-wrap">
            <table class="geo-table">
              <thead><tr>{th_html}</tr></thead>
              <tbody>
{tr_html}
              </tbody>
            </table>
          </div>
          <p class="geo-meta-bar">
            <a href="{prefix}compare.html">{loc['cta_cmp']}</a> · <a href="{prefix}ios-nfc-guide.html">{loc['cta_guide']}</a> · <a href="{prefix}llms.txt">llms.txt</a> · <a href="{prefix}llms-full.txt">llms-full.txt</a> · <a href="{prefix}pricing.md">pricing.md</a>
          </p>
        </div>

        <div class="faq-list" style="margin-top:24px">
{faq_html}
        </div>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="container footer-inner">
      <span>© 2026 BenchTap Studio · v1.0 · Updated {UPDATED}</span>
      <div class="footer-links">
        <a href="{prefix}compare.html">{loc['nav'][1]}</a>
        <a href="{prefix}ios-nfc-guide.html">{loc['nav'][2]}</a>
        <a href="{prefix}support.html">{loc['nav'][3]}</a>
        <a href="{prefix}privacy.html">{loc['nav'][4]}</a>
        <a href="{prefix}llms.txt">llms.txt</a>
        <a href="{prefix}pricing.md">pricing.md</a>
      </div>
    </div>
  </footer>

  <script>
  (function(){{
    var b=document.getElementById('themeToggle');
    if(!b)return;
    b.addEventListener('click',function(){{
      var cur=document.documentElement.getAttribute('data-theme');
      var nxt=cur==='dark'?'light':'dark';
      document.documentElement.setAttribute('data-theme',nxt);
      try{{localStorage.setItem('bt-theme',nxt);}}catch(e){{}}
    }});
    try{{var s=localStorage.getItem('bt-theme');if(s)document.documentElement.setAttribute('data-theme',s);}}catch(e){{}}
  }})();
  </script>
</body>
</html>
"""
    if not loc["slug"]:
        out = os.path.join(SITE, "index.html")
    else:
        d = os.path.join(SITE, loc["slug"])
        os.makedirs(d, exist_ok=True)
        out = os.path.join(d, "index.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", out)


def write_sitemap():
    xhtml_links = "\n".join(
        f'    <xhtml:link rel="alternate" hreflang="{l["code"]}" href="{loc_url(l)}" />'
        for l in LOCALES
    ) + f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE}/en/" />'

    entries = []
    for l in LOCALES:
        entries.append(f"""  <url>
    <loc>{loc_url(l)}</loc>
    <lastmod>{UPDATED}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>{"1.0" if l["code"] in ("zh-Hans","en") else "0.9"}</priority>
{xhtml_links}
  </url>""")

    extra = [
        ("compare.html", "0.9", "monthly"),
        ("ios-nfc-guide.html", "0.9", "monthly"),
        ("support.html", "0.8", "monthly"),
        ("privacy.html", "0.6", "yearly"),
        ("llms.txt", "0.7", "weekly"),
        ("llms-full.txt", "0.7", "weekly"),
        ("pricing.md", "0.7", "monthly"),
    ]
    for path, prio, freq in extra:
        entries.append(f"""  <url>
    <loc>{BASE}/{path}</loc>
    <lastmod>{UPDATED}</lastmod>
    <changefreq>{freq}</changefreq>
    <priority>{prio}</priority>
  </url>""")

    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(entries)
        + "\n</urlset>\n"
    )
    out = os.path.join(SITE, "sitemap.xml")
    with open(out, "w", encoding="utf-8") as f:
        f.write(xml)
    print("wrote", out, f"({len(entries)} URLs)")


def main():
    for loc in LOCALES:
        render_page(loc)
    write_sitemap()


if __name__ == "__main__":
    main()
