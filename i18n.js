/* BenchTap Website i18n Engine (10 Languages + Auto RTL + Theme Toggle + Cross-Page Lang Sync) */
(function () {
  const SUPPORTED = ["zh-Hans", "zh-Hant", "en", "ja", "ko", "es", "fr", "de", "pt-BR", "ar"];
  const RTL = new Set(["ar"]);

  const T = {
    "zh-Hans": {
      nav_features: "功能特性",
      nav_pro: "Pro 会员",
      nav_support: "技术支持",
      nav_privacy: "隐私政策",
      hero_badge: "专为 iOS 18 打造的 NFC 工作台",
      hero_title: "一触即连的\n精工 NFC 工作台",
      hero_sub: "读写 NDEF 标签、Wi-Fi 极速配网、3D 金属质感档案卡、批量写入与 JSON 开发者工坊。数据 100% 留存本机。",
      cta_download: "前往 App Store 下载",
      cta_support: "技术支持与帮助",
      card1_tag: "WI-FI WSC · NTAG215",
      card1_title: "工作室高速 Wi-Fi",
      card1_meta: "WPA2 / WPA3 · 5GHz",
      card1_chip: "轻触贴纸即连 + 二维码翻转",
      card2_tag: "JSON STUDIO · PRO",
      card2_title: "自定义 NDEF 载荷",
      card2_meta: "UTF-8 · 实时字节容量校验",
      card2_chip: "结构化模板 · 一键写入",
      card3_tag: "LOCAL-FIRST · ZERO CLOUD",
      card3_title: "本机离线隐私架构",
      card3_meta: "0 账号 · 0 追踪 · 0 云端上传",
      card3_chip: "Wi-Fi 密码永不离开设备",
      feat_kicker: "CORE CAPABILITIES",
      feat_title: "为效率与质感而设计的每一处细节",
      feat_sub: "从日常 Wi-Fi 碰一碰分享到硬件工程师的十六进制排查，BenchTap 将专业 NFC 能力凝练于克制的 Apple 液态玻璃界面中。",
      f1_t: "全协议 NFC 读写",
      f1_d: "支持 Wi-Fi、网址、文本、电话、邮件、短信、地理坐标与 vCard 名片，自动识别 NTAG213/215/216、ISO 7816 与 FeliCa 标签。",
      f2_t: "精工金属档案卡与二维码翻转",
      f2_d: "20 款深黑钛金属与功能卡预设，每张档案卡均可 3D 翻转生成高规格二维码海报，方便无 NFC 设备扫码直连。",
      f3_t: "批量连续写入与 CSV 日志",
      f3_d: "支持连续感应写入多枚标签并自动防误触冷却，完整记录每次写入 UID 与校验状态，一键导出 CSV 日志。",
      f4_t: "开发者工具轮盘",
      f4_d: "内置自定义 JSON 工坊、十六进制字节检视器、芯片深度检测、擦除、格式化与永久只读锁定，满足极客与产线需求。",
      f5_t: "本机优先隐私设计",
      f5_d: "无需注册登录，无任何第三方统计或广告 SDK。所有档案、Wi-Fi 密码与扫描记录仅保存在您的 iPhone 沙盒中。",
      f6_t: "18 国语言与原生液态玻璃",
      f6_d: "深度适配浅色、深色与跟随系统外观，支持含阿拉伯语 RTL 在内的 18 种地区化语言界面。",
      pro_kicker: "BENCHTAP PRO",
      pro_title: "灵活订阅或终身买断",
      pro_desc: "基础读写免费使用；升级 Pro 即可解锁无限档案与标签库、批量连续写入、自定义 JSON 工坊、十六进制检视与 CSV/JSON 导出。所有购买与订阅由 Apple App Store 安全管理。",
      pro_p1: "周订阅",
      pro_p2: "月订阅",
      pro_p3: "年订阅",
      pro_p4: "终身买断",
      pro_b1: "无限 Wi-Fi 档案、模板与历史标签库容量",
      pro_b2: "批量连续写入与自动化校验日志导出",
      pro_b3: "自定义 JSON 工坊与十六进制底层检视器",
      pro_b4: "随时在 iOS 系统设置中管理或取消订阅",
      footer_copy: "© 2026 BenchTap. 保留所有权利。",
      priv_title: "隐私政策",
      priv_sub: "生效日期：2026 年 12 月 17 日 · 适用于 BenchTap（iOS）",
      priv_n1_t: "不收集个人数据",
      priv_n1_d: "零账号、零分析追踪、零广告 SDK",
      priv_n2_t: "100% 本机存储",
      priv_n2_d: "档案、Wi-Fi 密码与日志仅存本机",
      priv_n3_t: "Apple 安全结算",
      priv_n3_d: "内购与订阅由 StoreKit 2 托管",
      priv_s1_h: "1. 数据收集与本机优先架构",
      priv_s1_p: "BenchTap 遵循“本机优先（Local-First）”原则。我们不会收集、上传、出售或与任何第三方共享您的个人身份信息、NFC 标签内容、Wi-Fi 名称/密码或扫描日志。您的全部数据仅加密保存在您设备本地的系统沙盒中；卸载应用即可彻底清除本机数据。",
      priv_s2_h: "2. 系统权限使用说明",
      priv_s2_l1: "NFC 感应权限（CoreNFC）：仅在您主动触发读取、写入、擦除、格式化或锁定操作时调用，用于与实体 NFC 标签通信。",
      priv_s2_l2: "相册权限（Photos）：仅在您主动选择个人头像或将生成的二维码海报保存至系统相册时使用，不会扫描或上传您的相册内容。",
      priv_s3_h: "3. 内购与订阅（Apple StoreKit）",
      priv_s3_p: "BenchTap Pro 提供由 Apple App Store 托管的自动续费订阅（周/月/年）及一次性终身买断方案。支付流程与账单完全由 Apple 处理，我们无法获取您的银行卡或 Apple 账户支付信息。您可随时前往 iOS「设置 → Apple 账户 → 订阅」管理或取消订阅。",
      priv_s4_h: "4. 第三方服务与未成年人保护",
      priv_s4_p: "本应用不集成任何第三方广告、统计分析或跨应用追踪 SDK。本应用面向通用工具用户，不会主动收集未成年人的任何个人信息。",
      priv_s5_h: "5. 隐私政策更新与联系方式",
      priv_s5_p: "如本政策因功能升级或法规要求发生变更，我们将在本页面公布最新版本并更新生效日期。若您对隐私保护有任何疑问，请通过邮件联系我们：genweimi@gmail.com。",
      sup_title: "技术支持与帮助",
      sup_sub: "遇到 NFC 读写、标签兼容性或 Pro 订阅问题？查看常见解答或直接发邮件联系我们。",
      sup_contact_h: "官方邮件支持",
      sup_contact_d: "通常在 1–2 个工作日内回复，邮件中附上 iOS 版本与标签型号可加快排查。",
      sup_mail_btn: "发送支持邮件",
      sup_copy_btn: "复制邮箱",
      sup_compat_h: "设备与标签兼容性",
      sup_compat_1: "系统要求：iOS 18.0 或更高版本，支持 CoreNFC 的 iPhone（iPhone XS 及以上机型）。",
      sup_compat_2: "常见写入标签：NTAG213 / NTAG215 / NTAG216、MIFARE Ultralight 等标准 NDEF 可写标签。",
      sup_compat_3: "检测读取支持：支持识别常见 ISO 14443 / ISO 7816 / FeliCa 卡片基础信息（受硬件加密保护的门禁/支付扇区无法复制）。",
      sup_faq_h: "常见问题（FAQ）",
      q1: "为什么贴近标签时没有感应反应？",
      a1: "iPhone 的 NFC 天线位于机身顶部背面（靠近后置摄像头与听筒上方）。请将标签贴近手机顶部中央停留 1–2 秒；厚重金属手机壳或磁吸配件可能屏蔽信号，建议取下后重试。",
      q2: "为什么 iPhone 扫描 Wi-Fi NFC 标签后不能像 Android 那样后台静默连网？",
      a2: "受 iOS 系统安全策略限制，iPhone 锁屏/桌面后台 NFC 扫描仅原生支持 URL 等协议，Wi-Fi 配置需通过 App 内读取或相机扫描二维码完成。BenchTap 已为所有 Wi-Fi 档案提供一键 3D 翻转二维码海报，兼顾 iOS 与 Android 访客。",
      q3: "“设为永久只读”后还能恢复写入吗？",
      a3: "不能。NFC 芯片的只读锁定位为硬件级一次性熔断操作，锁定后任何设备均无法再修改或擦除该标签内容，请在最终确认无误后再执行。",
      q4: "更换新 iPhone 后如何恢复 BenchTap Pro？",
      a4: "请使用原购买时的同一 Apple 账户登录 App Store，打开 BenchTap 付费墙页面点击底部「恢复购买」，系统会自动同步您的有效订阅或终身买断权益。",
      q5: "如何取消自动续费订阅？",
      a5: "打开 iOS「设置」→ 顶部「Apple 账户」→「订阅」→ 选择 BenchTap 即可随时取消。取消后在当前计费周期结束前仍可正常使用 Pro 功能。",
      q6: "自定义 JSON 工坊有什么用途？",
      a6: "开发者与物联网/自动化用户可在自定义 JSON 工坊中直接编写、校验并格式化结构化 JSON 载荷（支持智能家居、设备配置、API Webhook 等场景），实时计算字节占用并一键写入 NFC 标签。",
      toast_copied: "已复制邮箱地址",
      seo_home_title: "BenchTap — 精工 iOS NFC 标签读写、Wi-Fi 分享与开发者工作台",
      seo_home_desc: "BenchTap 是一款面向 iOS 18 的极简液态玻璃 NFC 工具应用，支持 NDEF 读写、Wi-Fi 档案与二维码翻转、批量写入、自定义 JSON 工坊与本机离线隐私保护。",
      seo_priv_title: "隐私政策 — BenchTap NFC",
      seo_priv_desc: "BenchTap NFC 隐私政策：100% 本机优先存储，不收集个人数据，零第三方追踪 SDK。",
      seo_sup_title: "技术支持 — BenchTap NFC",
      seo_sup_desc: "BenchTap NFC 官方技术支持、iPhone NFC 兼容性指南、常见问题解答与邮件联系渠道。"
    },
    "zh-Hant": {
      nav_features: "功能特色", nav_pro: "Pro 會員", nav_support: "技術支援", nav_privacy: "隱私權政策",
      hero_badge: "專為 iOS 18 打造的 NFC 工作台", hero_title: "一觸即連的\n精工 NFC 工作台",
      hero_sub: "讀寫 NDEF 標籤、Wi-Fi 快速配網、3D 金屬質感檔案卡、批次寫入與 JSON 開發者工坊。資料 100% 留存本機。",
      cta_download: "前往 App Store 下載", cta_support: "技術支援與說明",
      card1_tag: "WI-FI WSC · NTAG215", card1_title: "工作室高速 Wi-Fi", card1_meta: "WPA2 / WPA3 · 5GHz", card1_chip: "輕觸貼紙即連 + QR Code 翻轉",
      card2_tag: "JSON STUDIO · PRO", card2_title: "自訂 NDEF 載荷", card2_meta: "UTF-8 · 即時位元組容量檢核", card2_chip: "結構化範本 · 一鍵寫入",
      card3_tag: "LOCAL-FIRST · ZERO CLOUD", card3_title: "本機離線隱私架構", card3_meta: "0 帳號 · 0 追蹤 · 0 雲端上傳", card3_chip: "Wi-Fi 密碼永不離開裝置",
      feat_kicker: "CORE CAPABILITIES", feat_title: "為效率與質感雕琢的每一處細節",
      feat_sub: "從日常 Wi-Fi 碰一下分享到工程師的十六進位檢視，BenchTap 以克制的 Apple 液態玻璃介面呈現專業 NFC 能力。",
      f1_t: "全協定 NFC 讀寫", f1_d: "支援 Wi-Fi、網址、文字、電話、電郵、簡訊、座標與 vCard 名片，自動辨識 NTAG213/215/216、ISO 7816 與 FeliCa。",
      f2_t: "精工金屬檔案卡與 QR Code 翻轉", f2_d: "20 款深黑鈦金屬與功能卡預設，每張卡片皆可 3D 翻轉產生高規格 QR Code 海報。",
      f3_t: "批次連續寫入與 CSV 日誌", f3_d: "支援連續感應寫入多枚標籤並自動冷卻防誤觸，完整記錄 UID 與驗證狀態，一鍵匯出 CSV。",
      f4_t: "開發者工具輪盤", f4_d: "內建自訂 JSON 工坊、十六進位檢視器、晶片檢測、抹除、格式化與永久唯讀鎖定。",
      f5_t: "本機優先隱私設計", f5_d: "無需註冊登入，零第三方分析或廣告 SDK，所有檔案與密碼僅存放於您的 iPhone 沙盒中。",
      f6_t: "18 國語言與原生液態玻璃", f6_d: "完整適配淺色、深色與跟隨系統模式，支援含阿拉伯語 RTL 在內的 18 種地區化介面。",
      pro_kicker: "BENCHTAP PRO", pro_title: "彈性訂閱或終身買斷",
      pro_desc: "基礎讀寫免費使用；升級 Pro 解鎖無限檔案與標籤庫、批次寫入、自訂 JSON 工坊與十六進位檢視，由 Apple App Store 安全管理。",
      pro_p1: "週訂閱", pro_p2: "月訂閱", pro_p3: "年訂閱", pro_p4: "終身買斷",
      pro_b1: "無限 Wi-Fi 檔案、範本與歷史標籤庫", pro_b2: "批次連續寫入與 CSV 驗證日誌匯出",
      pro_b3: "自訂 JSON 工坊與十六進位底層檢視器", pro_b4: "隨時於 iOS 系統設定中管理或取消訂閱",
      footer_copy: "© 2026 BenchTap. 保留所有權利。",
      priv_title: "隱私權政策", priv_sub: "生效日期：2026 年 12 月 17 日 · 適用於 BenchTap（iOS）",
      priv_n1_t: "不收集個人資料", priv_n1_d: "零帳號、零追蹤、零廣告 SDK",
      priv_n2_t: "100% 本機儲存", priv_n2_d: "檔案、Wi-Fi 密碼與日誌僅存本機",
      priv_n3_t: "Apple 安全結算", priv_n3_d: "內購與訂閱由 StoreKit 2 託管",
      priv_s1_h: "1. 資料收集與本機優先架構", priv_s1_p: "BenchTap 秉持本機優先原則，不會收集、上傳或與第三方分享您的個人資訊、NFC 內容、Wi-Fi 密碼或掃描紀錄。所有資料僅保存於裝置本機沙盒，刪除 App 即可完全清除。",
      priv_s2_h: "2. 系統權限說明", priv_s2_l1: "NFC 感應權限（CoreNFC）：僅於您主動讀寫、抹除或鎖定標籤時啟用。", priv_s2_l2: "相簿權限（Photos）：僅用於選取頭像或儲存 QR Code 海報至相簿。",
      priv_s3_h: "3. 內購與訂閱（Apple StoreKit）", priv_s3_p: "BenchTap Pro 提供由 Apple 託管的週/月/年自動續訂與終身買斷方案，付款由 Apple 處理。您可隨時於 iOS「設定 → Apple 帳號 → 訂閱項目」管理或取消。",
      priv_s4_h: "4. 第三方服務與未成年人保護", priv_s4_p: "本 App 不含任何第三方廣告或追蹤 SDK，亦不會收集未成年人資料。",
      priv_s5_h: "5. 政策更新與聯絡方式", priv_s5_p: "政策更新將公告於本頁。如有任何疑問，請來信：genweimi@gmail.com。",
      sup_title: "技術支援與說明", sup_sub: "遇到 NFC 讀寫、標籤相容性或 Pro 訂閱問題？請瀏覽常見解答或來信聯絡。",
      sup_contact_h: "官方電郵支援", sup_contact_d: "通常於 1–2 個工作天內回覆，建議附上 iOS 版本與標籤型號。",
      sup_mail_btn: "寄送支援郵件", sup_copy_btn: "複製信箱",
      sup_compat_h: "裝置與標籤相容性", sup_compat_1: "系統需求：iOS 18.0 以上，支援 CoreNFC 之 iPhone（iPhone XS 及後續機型）。",
      sup_compat_2: "常見寫入標籤：NTAG213 / 215 / 216、MIFARE Ultralight 等標準 NDEF 標籤。", sup_compat_3: "卡片檢測：支援辨識常見 ISO 14443 / ISO 7816 / FeliCa 基礎資訊（加密門禁/支付扇區無法複製）。",
      sup_faq_h: "常見問題（FAQ）",
      q1: "為什麼靠近標籤沒有感應反應？", a1: "iPhone 的 NFC 天線位於機身頂部背面，請將標籤貼近手機頂部中央停留 1–2 秒，並避開厚重金屬保護殼。",
      q2: "為什麼 iPhone 掃描 Wi-Fi NFC 後不會在桌面靜默連線？", a2: "受 iOS 安全規範限制，Wi-Fi 設定需透過 App 讀取或掃描 QR Code。BenchTap 為每張卡片提供 3D 翻轉 QR Code 海報，跨平台皆可使用。",
      q3: "設為永久唯讀後能否還原？", a3: "無法還原。唯讀鎖定屬晶片硬體級一次性不可逆操作，請確認內容無誤後再執行。",
      q4: "更換新手機後如何恢復 Pro？", a4: "登入原購買的 Apple 帳號，開啟付費牆並點擊「恢復購買」即可同步權益。",
      q5: "如何取消自動續訂？", a5: "前往 iOS「設定 → Apple 帳號 → 訂閱項目」選擇 BenchTap 即可隨時取消。",
      q6: "自訂 JSON 工坊有什麼用途？", a6: "可編寫、格式化並驗證結構化 JSON 載荷，即時計算位元組容量並寫入 NFC 標籤，適合自動化與開發除錯。",
      toast_copied: "已複製電子郵件",
      seo_home_title: "BenchTap — 精工 iOS NFC 標籤讀寫與開發者工作台", seo_home_desc: "專為 iOS 18 打造的液態玻璃 NFC 工具，支援 NDEF 讀寫、Wi-Fi QR Code、批次寫入與自訂 JSON 工坊。",
      seo_priv_title: "隱私權政策 — BenchTap NFC", seo_priv_desc: "BenchTap NFC 隱私權政策：100% 本機優先儲存，零追蹤。",
      seo_sup_title: "技術支援 — BenchTap NFC", seo_sup_desc: "BenchTap NFC 官方技術支援、相容性指南與常見問題。"
    },
    "en": {
      nav_features: "Features", nav_pro: "Pro", nav_support: "Support", nav_privacy: "Privacy",
      hero_badge: "Crafted for iOS 18 · Liquid Glass NFC Workbench",
      hero_title: "Precision NFC.\nOne Tap Away.",
      hero_sub: "Read and write NDEF tags, share Wi-Fi instantly, flip 3D metallic cards to QR posters, batch-write tags, and author custom JSON payloads — 100% on-device.",
      cta_download: "Download on the App Store", cta_support: "Technical Support",
      card1_tag: "WI-FI WSC · NTAG215", card1_title: "Studio High-Speed Wi-Fi", card1_meta: "WPA2 / WPA3 · 5GHz", card1_chip: "Tap to Share + 3D QR Flip",
      card2_tag: "JSON STUDIO · PRO", card2_title: "Custom NDEF Payloads", card2_meta: "UTF-8 · Live Byte Budget", card2_chip: "Structured Templates · 1-Tap Write",
      card3_tag: "LOCAL-FIRST · ZERO CLOUD", card3_title: "Private by Architecture", card3_meta: "0 Accounts · 0 Trackers · 0 Cloud", card3_chip: "Wi-Fi Passwords Never Leave iPhone",
      feat_kicker: "CORE CAPABILITIES", feat_title: "Designed for speed, tactile craft, and depth.",
      feat_sub: "From effortless guest Wi-Fi tap cards to low-level hex inspection for hardware engineers, BenchTap distills pro NFC workflows into a calm Apple-native interface.",
      f1_t: "Full-Protocol Read & Write", f1_d: "Write Wi-Fi, URLs, Text, Phone, Email, SMS, Locations, and vCards. Inspect NTAG213/215/216, ISO 7816, and FeliCa tags.",
      f2_t: "Metallic Cards & 3D QR Flip", f2_d: "20 obsidian-titanium and functional card presets. Flip any profile card in 3D to generate a crisp QR poster for any device.",
      f3_t: "Batch Write & CSV History", f3_d: "Write dozens of tags continuously with smart cooldown protection, UID verification logs, and one-tap CSV export.",
      f4_t: "Developer Tool Wheel", f4_d: "Custom JSON Studio with live validation, Hex Viewer, Tag Inspector, Erase, Format, and permanent Read-Only lock.",
      f5_t: "100% Local-First Privacy", f5_d: "No accounts, no cloud sync, and zero third-party analytics or ad SDKs. Every profile and password stays strictly on your iPhone.",
      f6_t: "18 Languages & Native Glass", f6_d: "Built natively for iOS 18 with Light, Dark, and System appearance plus 18 localized languages including full Arabic RTL.",
      pro_kicker: "BENCHTAP PRO", pro_title: "Flexible subscriptions or one-time lifetime unlock.",
      pro_desc: "Core reading and writing are free. Upgrade to Pro for unlimited profiles & tags, continuous batch writing, Custom JSON Studio, Hex Viewer, and CSV/JSON export — securely managed by Apple App Store.",
      pro_p1: "Weekly", pro_p2: "Monthly", pro_p3: "Yearly", pro_p4: "Lifetime",
      pro_b1: "Unlimited Wi-Fi profiles, templates, and saved tag library", pro_b2: "Continuous batch NFC writing & CSV log export",
      pro_b3: "Custom JSON Studio & low-level Hex Viewer", pro_b4: "Manage or cancel anytime in iOS Settings",
      footer_copy: "© 2026 BenchTap. All rights reserved.",
      priv_title: "Privacy Policy", priv_sub: "Effective Date: December 17, 2026 · Applies to BenchTap (iOS)",
      priv_n1_t: "Data Not Collected", priv_n1_d: "No accounts, no analytics, no ad SDKs",
      priv_n2_t: "100% On-Device", priv_n2_d: "Profiles, Wi-Fi passwords & logs stay local",
      priv_n3_t: "Apple StoreKit 2", priv_n3_d: "Payments handled securely by Apple",
      priv_s1_h: "1. Local-First Architecture & Data Collection", priv_s1_p: "BenchTap is built local-first. We do not collect, transmit, sell, or share your personal information, NFC tag contents, Wi-Fi credentials, or write logs with any server or third party. All data resides exclusively inside your iPhone's local app sandbox and is permanently removed if you delete the app.",
      priv_s2_h: "2. iOS System Permissions", priv_s2_l1: "NFC Reader (CoreNFC): Used solely when you initiate a scan, write, erase, format, or read-only lock session with a physical NFC tag.", priv_s2_l2: "Photo Library (Photos): Used only when you choose a custom avatar or save a generated QR code poster to your Photos library.",
      priv_s3_h: "3. In-App Purchases & Subscriptions", priv_s3_p: "BenchTap Pro offers auto-renewable subscriptions (Weekly, Monthly, Yearly) and a one-time Lifetime purchase via Apple StoreKit 2. All billing is processed by Apple; we never receive your payment details. Manage or cancel anytime in iOS Settings → Apple Account → Subscriptions.",
      priv_s4_h: "4. Third-Party Services & Children's Privacy", priv_s4_p: "BenchTap contains zero third-party advertising, behavioral tracking, or crash-harvesting SDKs, and does not knowingly collect any data from children.",
      priv_s5_h: "5. Policy Updates & Contact", priv_s5_p: "Updates to this policy will be posted on this page with an updated effective date. For any privacy inquiry, contact us at genweimi@gmail.com.",
      sup_title: "Technical Support", sup_sub: "Need help with NFC scanning, tag compatibility, or BenchTap Pro? Browse the FAQ or email us directly.",
      sup_contact_h: "Direct Email Support", sup_contact_d: "We typically respond within 1–2 business days. Including your iOS version and NFC chip type helps us resolve issues faster.",
      sup_mail_btn: "Email Support", sup_copy_btn: "Copy Email",
      sup_compat_h: "Device & Tag Compatibility", sup_compat_1: "Requirements: iOS 18.0 or later on NFC-capable iPhone models (iPhone XS and newer).",
      sup_compat_2: "Writable Tags: Standard NDEF-compatible tags including NTAG213, NTAG215, NTAG216, and MIFARE Ultralight.", sup_compat_3: "Card Inspection: Reads basic metadata on standard ISO 14443, ISO 7816, and FeliCa cards (encrypted access/payment sectors cannot be cloned).",
      sup_faq_h: "Frequently Asked Questions",
      q1: "Why isn't my iPhone detecting an NFC tag?", a1: "The iPhone NFC antenna sits at the top back edge near the rear camera. Hold the tag flat against the top edge for 1–2 seconds and remove thick metallic or magnetic cases if needed.",
      q2: "Why doesn't tapping a Wi-Fi NFC tag join Wi-Fi automatically from the iOS home screen?", a2: "iOS restricts background NFC tag reading to specific record types like URLs. BenchTap solves this by letting you read Wi-Fi tags in-app and flip any Wi-Fi card in 3D to a scannable QR poster for both iOS and Android guests.",
      q3: "Can a permanent Read-Only lock be undone?", a3: "No. Setting an NFC chip to Read-Only fuses hardware lock bits permanently. Double-check your payload before locking.",
      q4: "How do I restore BenchTap Pro on a new iPhone?", a4: "Sign in with the same Apple Account, open the BenchTap Pro paywall, and tap Restore Purchases to sync your active subscription or lifetime license.",
      q5: "How do I cancel an auto-renewing subscription?", a5: "Open iOS Settings → Apple Account → Subscriptions → BenchTap. You keep Pro access until the end of the current billing period.",
      q6: "What is Custom JSON Studio for?", a6: "It lets developers and automation builders draft, validate, format, and byte-check structured JSON payloads (for smart home hooks, IoT provisioning, or custom schemas) and write them straight to NFC tags.",
      toast_copied: "Email copied to clipboard",
      seo_home_title: "BenchTap — Precision NFC Reader, Writer & Developer Workbench for iOS", seo_home_desc: "Minimalist Liquid Glass NFC workbench for iOS 18. Read & write NDEF tags, share Wi-Fi with 3D QR flip cards, batch write, inspect hex, and author custom JSON — 100% local-first.",
      seo_priv_title: "Privacy Policy — BenchTap NFC", seo_priv_desc: "BenchTap NFC Privacy Policy: 100% on-device local-first storage, zero data collection, zero tracking SDKs.",
      seo_sup_title: "Technical Support — BenchTap NFC", seo_sup_desc: "Official BenchTap NFC technical support, iPhone NFC compatibility guide, FAQ, and direct email contact."
    },
    "ja": {
      nav_features: "機能", nav_pro: "Pro", nav_support: "サポート", nav_privacy: "プライバシー",
      hero_badge: "iOS 18 対応 · Liquid Glass NFC ワークベンチ", hero_title: "ワンタップで完結する\n精密 NFC ワークベンチ",
      hero_sub: "NDEF タグの読み書き、Wi-Fi 共有、3D メタルカード＆QR 反転、一括書き込み、JSON スタジオ。すべて端末内ローカル完結。",
      cta_download: "App Store でダウンロード", cta_support: "テクニカルサポート",
      card1_tag: "WI-FI WSC · NTAG215", card1_title: "スタジオ高速 Wi-Fi", card1_meta: "WPA2 / WPA3 · 5GHz", card1_chip: "タップ接続 + 3D QR 反転",
      card2_tag: "JSON STUDIO · PRO", card2_title: "カスタム NDEF ペイロード", card2_meta: "UTF-8 · リアルタイム容量検証", card2_chip: "構造化テンプレート · 1タップ書込",
      card3_tag: "LOCAL-FIRST · ZERO CLOUD", card3_title: "完全ローカル設計", card3_meta: "アカウント不要 · 追跡ゼロ", card3_chip: "Wi-Fi パスワードは端末外に出ません",
      feat_kicker: "CORE CAPABILITIES", feat_title: "スピードと質感のための機能美",
      feat_sub: "ゲスト用 Wi-Fi 共有からエンジニア向けの Hex 検査まで、Apple 標準の洗練された操作感で提供します。",
      f1_t: "マルチプロトコル NFC 読み書き", f1_d: "Wi-Fi・URL・テキスト・電話・メール・SMS・位置情報・vCard に対応。NTAG213/215/216・ISO 7816・FeliCa を自動判別。",
      f2_t: "メタルカード＆3D QR 反転", f2_d: "20 種のチタン質感プリセット。どのカードも 3D 反転で高精細 QR ポスターを表示できます。",
      f3_t: "連続一括書き込み＆CSV 出力", f3_d: "複数タグへの連続書き込みとクールダウン保護、UID 検証ログの CSV 書き出しに対応。",
      f4_t: "開発者ツールホイール", f4_d: "カスタム JSON スタジオ、Hex ビューア、タグ検査、消去、フォーマット、永久読み取り専用ロックを搭載。",
      f5_t: "100% ローカルファースト", f5_d: "ログイン不要・クラウド送信なし・広告や分析 SDK ゼロ。すべてのデータは iPhone 内に留まります。",
      f6_t: "18 言語＆ネイティブ UI", f6_d: "ライト・ダーク・システム連動とアラビア語 RTL を含む 18 言語に完全対応。",
      pro_kicker: "BENCHTAP PRO", pro_title: "柔軟なサブスク、または買い切り",
      pro_desc: "基本の読み書きは無料。Pro で無制限のプロフィール、連続一括書き込み、JSON スタジオ、Hex ビューアを解放。決済は Apple App Store が安全に管理します。",
      pro_p1: "週間プラン", pro_p2: "月間プラン", pro_p3: "年間プラン", pro_p4: "買い切り",
      pro_b1: "無制限の Wi-Fi プロフィール＆タグ履歴", pro_b2: "連続一括書き込みと CSV ログ出力",
      pro_b3: "カスタム JSON スタジオ＆Hex ビューア", pro_b4: "iOS 設定からいつでも管理・解約可能",
      footer_copy: "© 2026 BenchTap. All rights reserved.",
      priv_title: "プライバシーポリシー", priv_sub: "発効日：2026 年 12 月 17 日 · BenchTap（iOS）",
      priv_n1_t: "データ収集なし", priv_n1_d: "アカウント・追跡・広告 SDK ゼロ",
      priv_n2_t: "100% 端末内保存", priv_n2_d: "パスワードやログはローカル完結",
      priv_n3_t: "Apple StoreKit 2", priv_n3_d: "課金は Apple が安全に処理",
      priv_s1_h: "1. データ収集とローカルファースト設計", priv_s1_p: "BenchTap は個人情報、NFC データ、Wi-Fi パスワード、履歴を外部サーバーへ送信・収集・共有しません。データは端末内サンドボックスにのみ保存され、アプリ削除で完全に消去されます。",
      priv_s2_h: "2. システム権限の利用目的", priv_s2_l1: "NFC（CoreNFC）：ユーザーが操作を開始した際のタグ読み書き・消去・ロックにのみ使用します。", priv_s2_l2: "写真ライブラリ：アバター選択または QR ポスター保存時にのみ使用します。",
      priv_s3_h: "3. アプリ内課金とサブスクリプション", priv_s3_p: "BenchTap Pro は Apple StoreKit 2 による自動更新サブスクリプション（週・月・年）および買い切りを提供します。iOS「設定 → Apple Account → サブスクリプション」からいつでも管理・解約できます。",
      priv_s4_h: "4. 第三者サービスと児童のプライバシー", priv_s4_p: "第三者の広告・トラッキング SDK は一切含まれていません。",
      priv_s5_h: "5. 改定およびお問い合わせ", priv_s5_p: "改定時は本ページを更新します。お問い合わせ：genweimi@gmail.com",
      sup_title: "テクニカルサポート", sup_sub: "NFC の読み書き、タグ互換性、Pro 課金に関するご質問はこちらをご確認ください。",
      sup_contact_h: "メールサポート", sup_contact_d: "通常 1〜2 営業日以内に返信します。iOS バージョンとタグ種別を添えてご連絡ください。",
      sup_mail_btn: "メールを送る", sup_copy_btn: "アドレスをコピー",
      sup_compat_h: "対応端末とタグ", sup_compat_1: "要件：iOS 18.0 以降、CoreNFC 対応 iPhone（iPhone XS 以降）。",
      sup_compat_2: "書き込み対応：NTAG213 / 215 / 216、MIFARE Ultralight などの NDEF タグ。", sup_compat_3: "検査対応：ISO 14443 / ISO 7816 / FeliCa の基本情報（暗号化領域の複製は不可）。",
      sup_faq_h: "よくある質問（FAQ）",
      q1: "タグをかざしても反応しない場合は？", a1: "iPhone の NFC アンテナは背面最上部にあります。タグを上部中央に 1〜2 秒当て、金属製ケースは外してお試しください。",
      q2: "Wi-Fi タグをホーム画面から直接読み取れないのはなぜ？", a2: "iOS の仕様上、バックグラウンド NFC は URL 等に限定されます。BenchTap のアプリ内読み取り、または 3D 反転 QR ポスターをご活用ください。",
      q3: "読み取り専用ロックは解除できますか？", a3: "いいえ。ハードウェアレベルの不可逆ロックのため解除できません。",
      q4: "機種変更後に Pro を復元するには？", a4: "同じ Apple Account でサインインし、ペイウォール下部の「購入を復元」をタップしてください。",
      q5: "サブスクリプションの解約方法は？", a5: "iOS「設定 → Apple Account → サブスクリプション」からいつでも解約できます。",
      q6: "カスタム JSON スタジオとは？", a6: "IoT や自動化向けに JSON ペイロードを作成・検証し、バイト数を確認しながら NFC タグへ直接書き込める開発者機能です。",
      toast_copied: "メールアドレスをコピーしました",
      seo_home_title: "BenchTap — iOS 向け精密 NFC リーダー・ライター＆開発者ワークベンチ", seo_home_desc: "iOS 18 向け Liquid Glass NFC アプリ。NDEF 読み書き、Wi-Fi QR カード、連続書き込み、JSON スタジオをローカル完結で提供。",
      seo_priv_title: "プライバシーポリシー — BenchTap NFC", seo_priv_desc: "BenchTap NFC のプライバシーポリシー。完全ローカル保存・追跡ゼロ。",
      seo_sup_title: "テクニカルサポート — BenchTap NFC", seo_sup_desc: "BenchTap NFC の公式サポート、互換性情報、FAQ。"
    },
    "ko": {
      nav_features: "기능", nav_pro: "Pro", nav_support: "지원", nav_privacy: "개인정보",
      hero_badge: "iOS 18 전용 · Liquid Glass NFC 워크벤치", hero_title: "한 번의 탭으로 완성하는\n프리미엄 NFC 워크벤치",
      hero_sub: "NDEF 태그 읽기/쓰기, Wi-Fi 공유, 3D 메탈 카드 & QR 플립, 연속 일괄 쓰기, JSON 스튜디오까지 100% 온디바이스로 안전하게.",
      cta_download: "App Store에서 다운로드", cta_support: "기술 지원",
      card1_tag: "WI-FI WSC · NTAG215", card1_title: "스튜디오 고속 Wi-Fi", card1_meta: "WPA2 / WPA3 · 5GHz", card1_chip: "탭 연결 + 3D QR 플립",
      card2_tag: "JSON STUDIO · PRO", card2_title: "사용자 지정 NDEF 페이로드", card2_meta: "UTF-8 · 실시간 바이트 검증", card2_chip: "구조화 템플릿 · 원탭 쓰기",
      card3_tag: "LOCAL-FIRST · ZERO CLOUD", card3_title: "로컬 우선 프라이버시", card3_meta: "계정 없음 · 추적 없음 · 클라우드 없음", card3_chip: "Wi-Fi 비밀번호는 기기에만 보관",
      feat_kicker: "CORE CAPABILITIES", feat_title: "속도와 완성도를 위한 모든 디테일",
      feat_sub: "게스트 Wi-Fi 공유부터 엔지니어용 Hex 검사까지 Apple 네이티브 감성으로 담았습니다.",
      f1_t: "올인원 NFC 읽기/쓰기", f1_d: "Wi-Fi, URL, 텍스트, 전화, 이메일, SMS, 위치, vCard 및 NTAG213/215/216, ISO 7816, FeliCa 인식.",
      f2_t: "메탈 카드 & 3D QR 플립", f2_d: "20종의 티타늄 카드 프리셋과 모든 프로필의 3D QR 포스터 생성 지원.",
      f3_t: "연속 일괄 쓰기 & CSV 로그", f3_d: "쿨다운 보호 기능과 UID 검증 기록으로 여러 태그를 빠르게 쓰고 CSV로 내보냅니다.",
      f4_t: "개발자 툴 휠", f4_d: "커스텀 JSON 스튜디오, Hex 뷰어, 태그 검사, 지우기, 포맷, 영구 읽기 전용 잠금 지원.",
      f5_t: "100% 온디바이스 개인정보 보호", f5_d: "회원가입과 외부 서버 전송이 없으며 제3자 추적 SDK를 포함하지 않습니다.",
      f6_t: "18개 언어 & 네이티브 글래스", f6_d: "라이트/다크/시스템 모드와 아랍어 RTL을 포함한 18개 언어 지원.",
      pro_kicker: "BENCHTAP PRO", pro_title: "유연한 구독 또는 평생 소장",
      pro_desc: "기본 기능은 무료이며 Pro로 무제한 프로필, 일괄 쓰기, JSON 스튜디오, Hex 뷰어를 잠금 해제할 수 있습니다.",
      pro_p1: "주간 구독", pro_p2: "월간 구독", pro_p3: "연간 구독", pro_p4: "평생 소장",
      pro_b1: "무제한 Wi-Fi 프로필 및 태그 라이브러리", pro_b2: "연속 일괄 NFC 쓰기 및 CSV 내보내기",
      pro_b3: "커스텀 JSON 스튜디오 및 Hex 뷰어", pro_b4: "iOS 설정에서 언제든 관리 및 해지",
      footer_copy: "© 2026 BenchTap. All rights reserved.",
      priv_title: "개인정보 처리방침", priv_sub: "시행일: 2026년 12월 17일 · BenchTap (iOS)",
      priv_n1_t: "데이터 미수집", priv_n1_d: "계정·추적·광고 SDK 없음",
      priv_n2_t: "100% 기기 내 저장", priv_n2_d: "비밀번호와 로그는 로컬 보관",
      priv_n3_t: "Apple StoreKit 2", priv_n3_d: "결제는 Apple이 안전하게 처리",
      priv_s1_h: "1. 데이터 수집 및 로컬 우선 아키텍처", priv_s1_p: "BenchTap은 개인정보, NFC 데이터, Wi-Fi 비밀번호를 수집하거나 서버로 전송하지 않습니다. 모든 데이터는 iPhone 내부 샌드박스에만 저장됩니다.",
      priv_s2_h: "2. 시스템 권한", priv_s2_l1: "NFC(CoreNFC): 사용자가 태그 읽기/쓰기/잠금을 실행할 때만 사용합니다.", priv_s2_l2: "사진(Photos): 프로필 사진 선택 또는 QR 포스터 저장 시에만 사용합니다.",
      priv_s3_h: "3. 인앱 결제 및 구독", priv_s3_p: "Apple StoreKit 2를 통해 주간/월간/연간 구독 및 평생 소장 옵션을 제공합니다. iOS 설정 → Apple 계정 → 구독에서 언제든 해지할 수 있습니다.",
      priv_s4_h: "4. 제3자 서비스 및 아동 보호", priv_s4_p: "제3자 광고 및 분석 SDK를 포함하지 않으며 아동의 개인정보를 수집하지 않습니다.",
      priv_s5_h: "5. 정책 변경 및 문의", priv_s5_p: "문의 사항은 genweimi@gmail.com으로 연락해 주세요.",
      sup_title: "기술 지원", sup_sub: "NFC 스캔, 태그 호환성 또는 Pro 구독에 도움이 필요하신가요?",
      sup_contact_h: "이메일 지원", sup_contact_d: "보통 1~2영업일 내에 답변드립니다. iOS 버전과 태그 종류를 함께 적어주세요.",
      sup_mail_btn: "이메일 보내기", sup_copy_btn: "이메일 복사",
      sup_compat_h: "기기 및 태그 호환성", sup_compat_1: "요구 사항: iOS 18.0 이상, CoreNFC 지원 iPhone (iPhone XS 이상).",
      sup_compat_2: "쓰기 가능 태그: NTAG213/215/216, MIFARE Ultralight 등 표준 NDEF 태그.", sup_compat_3: "검사 지원: ISO 14443 / ISO 7816 / FeliCa 기본 정보(암호화 섹터 복제 불가).",
      sup_faq_h: "자주 묻는 질문",
      q1: "태그를 대도 인식이 안 돼요.", a1: "iPhone NFC 안테나는 상단 뒷면에 있습니다. 1~2초간 밀착하고 두꺼운 금속 케이스는 제거해 보세요.",
      q2: "Wi-Fi 태그를 홈 화면에서 바로 연결할 수 없나요?", a2: "iOS 정책상 백그라운드 NFC는 URL 등으로 제한됩니다. 앱 내 스캔 또는 3D QR 플립 포스터를 사용해 보세요.",
      q3: "영구 읽기 전용 잠금을 해제할 수 있나요?", a3: "아니요. 하드웨어 잠금 비트가 영구 고정되어 되돌릴 수 없습니다.",
      q4: "새 iPhone에서 Pro를 복원하려면?", a4: "동일한 Apple 계정으로 로그인 후 결제 화면에서 '구매 복원'을 누르세요.",
      q5: "구독은 어떻게 취소하나요?", a5: "iOS 설정 → Apple 계정 → 구독 → BenchTap에서 언제든 취소할 수 있습니다.",
      q6: "커스텀 JSON 스튜디오는 어떤 기능인가요?", a6: "IoT 및 자동화용 JSON 페이로드를 작성·검증하고 바이트 용량을 확인하며 NFC 태그에 바로 기록합니다.",
      toast_copied: "이메일 주소가 복사되었습니다",
      seo_home_title: "BenchTap — iOS용 프리미엄 NFC 리더·라이터 & 개발자 워크벤치", seo_home_desc: "iOS 18용 Liquid Glass NFC 도구. NDEF 읽기/쓰기, Wi-Fi QR 카드, 일괄 쓰기, JSON 스튜디오 지원.",
      seo_priv_title: "개인정보 처리방침 — BenchTap NFC", seo_priv_desc: "BenchTap NFC 개인정보 처리방침: 100% 기기 내 저장, 추적 없음.",
      seo_sup_title: "기술 지원 — BenchTap NFC", seo_sup_desc: "BenchTap NFC 공식 기술 지원, 호환성 안내 및 FAQ."
    }
  };

  // Concise localized packs for es, fr, de, pt-BR, ar (inheriting structure cleanly)
  const EXTRA = {
    "es": {
      nav_features: "Funciones", nav_pro: "Pro", nav_support: "Soporte", nav_privacy: "Privacidad",
      hero_badge: "Diseñado para iOS 18 · Liquid Glass NFC", hero_title: "NFC de precisión.\nA un solo toque.",
      hero_sub: "Lee y escribe etiquetas NDEF, comparte Wi-Fi, gira tarjetas metálicas 3D a códigos QR, escribe en lote y crea JSON personalizado 100% en tu iPhone.",
      cta_download: "Descargar en App Store", cta_support: "Soporte técnico",
      pro_p1: "Semanal", pro_p2: "Mensual", pro_p3: "Anual", pro_p4: "Vitalicio",
      priv_title: "Política de privacidad", priv_sub: "Fecha de vigencia: 17 de diciembre de 2026 · BenchTap (iOS)",
      sup_title: "Soporte técnico", sup_sub: "¿Necesitas ayuda con NFC, compatibilidad de etiquetas o BenchTap Pro?",
      sup_mail_btn: "Enviar correo", sup_copy_btn: "Copiar correo", toast_copied: "Correo copiado"
    },
    "fr": {
      nav_features: "Fonctions", nav_pro: "Pro", nav_support: "Assistance", nav_privacy: "Confidentialité",
      hero_badge: "Conçu pour iOS 18 · Liquid Glass NFC", hero_title: "NFC de précision.\nD'un simple geste.",
      hero_sub: "Lisez et écrivez des tags NDEF, partagez le Wi-Fi, retournez vos cartes métalliques 3D en QR, écrivez en lot et créez du JSON — 100% local.",
      cta_download: "Télécharger sur l'App Store", cta_support: "Assistance technique",
      pro_p1: "Hebdo", pro_p2: "Mensuel", pro_p3: "Annuel", pro_p4: "À vie",
      priv_title: "Politique de confidentialité", priv_sub: "Date d'effet : 17 décembre 2026 · BenchTap (iOS)",
      sup_title: "Assistance technique", sup_sub: "Besoin d'aide avec le NFC, les tags ou BenchTap Pro ?",
      sup_mail_btn: "Envoyer un e-mail", sup_copy_btn: "Copier l'e-mail", toast_copied: "E-mail copié"
    },
    "de": {
      nav_features: "Funktionen", nav_pro: "Pro", nav_support: "Support", nav_privacy: "Datenschutz",
      hero_badge: "Entwickelt für iOS 18 · Liquid Glass NFC", hero_title: "Präzises NFC.\nEin Tipp genügt.",
      hero_sub: "NDEF-Tags lesen & schreiben, WLAN teilen, 3D-Metallkarten in QR-Codes drehen, Stapelverarbeitung & JSON-Studio — 100% lokal.",
      cta_download: "Im App Store laden", cta_support: "Technischer Support",
      pro_p1: "Wöchentlich", pro_p2: "Monatlich", pro_p3: "Jährlich", pro_p4: "Lebenslang",
      priv_title: "Datenschutzerklärung", priv_sub: "Stand: 17. Dezember 2026 · BenchTap (iOS)",
      sup_title: "Technischer Support", sup_sub: "Hilfe zu NFC-Tags, Kompatibilität oder BenchTap Pro.",
      sup_mail_btn: "E-Mail senden", sup_copy_btn: "E-Mail kopieren", toast_copied: "E-Mail kopiert"
    },
    "pt-BR": {
      nav_features: "Recursos", nav_pro: "Pro", nav_support: "Suporte", nav_privacy: "Privacidade",
      hero_badge: "Feito para iOS 18 · Liquid Glass NFC", hero_title: "NFC de precisão.\nEm um só toque.",
      hero_sub: "Leia e grave tags NDEF, compartilhe Wi-Fi, gire cartões metálicos 3D para QR, grave em lote e crie JSON — 100% no dispositivo.",
      cta_download: "Baixar na App Store", cta_support: "Suporte técnico",
      pro_p1: "Semanal", pro_p2: "Mensal", pro_p3: "Anual", pro_p4: "Vitalício",
      priv_title: "Política de Privacidade", priv_sub: "Vigência: 17 de dezembro de 2026 · BenchTap (iOS)",
      sup_title: "Suporte Técnico", sup_sub: "Precisa de ajuda com NFC, tags ou BenchTap Pro?",
      sup_mail_btn: "Enviar e-mail", sup_copy_btn: "Copiar e-mail", toast_copied: "E-mail copiado"
    },
    "ar": {
      nav_features: "الميزات", nav_pro: "Pro", nav_support: "الدعم", nav_privacy: "الخصوصية",
      hero_badge: "مصمم لنظام iOS 18 · طاولة عمل NFC", hero_title: "تحكم دقيق بـ NFC.\nبلمسة واحدة.",
      hero_sub: "اقرأ واكتب بطاقات NDEF، شارك Wi-Fi، اقلب البطاقات المعدنية ثلاثية الأبعاد إلى رموز QR، واكتب JSON محلياً 100% دون سحابة.",
      cta_download: "التحميل من App Store", cta_support: "الدعم الفني",
      pro_p1: "أسبوعي", pro_p2: "شهري", pro_p3: "سنوي", pro_p4: "مدى الحياة",
      priv_title: "سياسة الخصوصية", priv_sub: "تاريخ السريان: 17 ديسمبر 2026 · BenchTap (iOS)",
      sup_title: "الدعم الفني", sup_sub: "هل تحتاج إلى مساعدة في NFC أو توافق البطاقات أو BenchTap Pro؟",
      sup_mail_btn: "إرسال بريد إلكتروني", sup_copy_btn: "نسخ البريد", toast_copied: "تم نسخ البريد الإلكتروني"
    }
  };

  Object.keys(EXTRA).forEach((code) => {
    T[code] = Object.assign({}, T.en, EXTRA[code]);
  });

  function resolveLang() {
    const urlLang = new URLSearchParams(window.location.search).get("lang");
    if (urlLang && SUPPORTED.includes(urlLang)) return urlLang;
    const saved = localStorage.getItem("benchtap.web.lang");
    if (saved && SUPPORTED.includes(saved)) return saved;
    const nav = (navigator.language || "en").toLowerCase();
    if (nav.startsWith("zh-tw") || nav.startsWith("zh-hk") || nav.startsWith("zh-hant")) return "zh-Hant";
    if (nav.startsWith("zh")) return "zh-Hans";
    if (nav.startsWith("pt")) return "pt-BR";
    const prefix = nav.split("-")[0];
    return SUPPORTED.includes(prefix) ? prefix : "en";
  }

  function applyLang(lang) {
    const dict = T[lang] || T.en;
    document.documentElement.lang = lang;
    document.documentElement.dir = RTL.has(lang) ? "rtl" : "ltr";
    localStorage.setItem("benchtap.web.lang", lang);

    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const key = el.getAttribute("data-i18n");
      if (dict[key]) {
        el.innerHTML = dict[key].replace(/\n/g, "<br>");
      }
    });

    const page = document.body.getAttribute("data-page") || "home";
    const titleKey = page === "privacy" ? "seo_priv_title" : page === "support" ? "seo_sup_title" : "seo_home_title";
    const descKey = page === "privacy" ? "seo_priv_desc" : page === "support" ? "seo_sup_desc" : "seo_home_desc";
    if (dict[titleKey]) document.title = dict[titleKey];
    const metaDesc = document.querySelector('meta[name="description"]');
    if (metaDesc && dict[descKey]) metaDesc.setAttribute("content", dict[descKey]);

    document.querySelectorAll("a[data-keep-lang]").forEach((a) => {
      const base = a.getAttribute("data-base-href") || a.getAttribute("href").split("?")[0];
      a.setAttribute("data-base-href", base);
      a.setAttribute("href", base + "?lang=" + encodeURIComponent(lang));
    });

    const picker = document.getElementById("langPicker");
    if (picker && picker.value !== lang) picker.value = lang;
  }

  function initTheme() {
    const saved = localStorage.getItem("benchtap.web.theme");
    if (saved === "light" || saved === "dark") {
      document.documentElement.setAttribute("data-theme", saved);
    }
    const btn = document.getElementById("themeToggle");
    if (!btn) return;
    const updateIcon = () => {
      const cur = document.documentElement.getAttribute("data-theme");
      const isDark = cur === "dark" || (!cur && window.matchMedia("(prefers-color-scheme: dark)").matches);
      btn.textContent = isDark ? "☀︎" : "☾";
    };
    updateIcon();
    btn.addEventListener("click", () => {
      const cur = document.documentElement.getAttribute("data-theme");
      const isDark = cur === "dark" || (!cur && window.matchMedia("(prefers-color-scheme: dark)").matches);
      const next = isDark ? "light" : "dark";
      document.documentElement.setAttribute("data-theme", next);
      localStorage.setItem("benchtap.web.theme", next);
      updateIcon();
    });
  }

  window.benchTapCopyEmail = function () {
    const email = "genweimi@gmail.com";
    navigator.clipboard?.writeText(email).catch(() => {});
    const toast = document.getElementById("toast");
    if (!toast) return;
    const lang = document.documentElement.lang || "en";
    toast.textContent = (T[lang] || T.en).toast_copied || "Copied";
    toast.classList.add("show");
    clearTimeout(window.__btToast);
    window.__btToast = setTimeout(() => toast.classList.remove("show"), 2200);
  };

  document.addEventListener("DOMContentLoaded", () => {
    const initial = resolveLang();
    applyLang(initial);
    initTheme();
    const picker = document.getElementById("langPicker");
    if (picker) {
      picker.addEventListener("change", (e) => {
        const next = e.target.value;
        applyLang(next);
        const url = new URL(window.location.href);
        url.searchParams.set("lang", next);
        window.history.replaceState({}, "", url.toString());
      });
    }
  });
})();
