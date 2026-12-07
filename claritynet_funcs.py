"""مولّد تلقائياً — مكتبة claritynet لـ APL.

مكتبة claritynet للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية claritynet، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLARITYNET_FUNCS = {
    "كلاريتينيت_اكتيونس_افتح_عند_كومبوتير": "claritynet.actions.open_on_computer",
    "كلاريتينيت_اكتيونس_بروب": "claritynet.actions.probe",
    "كلاريتينيت_اكتيونس_ديسكتوب_نوتيفي": "claritynet.actions.desktop_notify",
    "كلاريتينيت_اكتيونس_ديسكتوب_يكسيك": "claritynet.actions.desktop_exec",
    "كلاريتينيت_اكتيونس_ستارتوب_ملف": "claritynet.actions.startup_file",
    "كلاريتينيت_اكتيونس_ستارتوب_ينابليد": "claritynet.actions.startup_enabled",
    "كلاريتينيت_اكتيونس_ضبط_ستارتوب": "claritynet.actions.set_startup",
    "كلاريتينيت_اكتيونس_لاونتش_كوماند": "claritynet.actions.launch_command",
    "كلاريتينيت_اكتيونس_واك": "claritynet.actions.wake",
    "كلاريتينيت_تري_تري": "claritynet.tray.Tray",
    "كلاريتينيت_تري_تري_إيقاف": "claritynet.tray.Tray.stop",
    "كلاريتينيت_تري_تري_بدء": "claritynet.tray.Tray.start",
    "كلاريتينيت_تري_تري_تشوس": "claritynet.tray.Tray.choose",
    "كلاريتينيت_تري_تري_شو": "claritynet.tray.Tray.show",
    "كلاريتينيت_تري_تيب_نص": "claritynet.tray.tip_text",
    "كلاريتينيت_تري_يكون_ملف": "claritynet.tray.icon_file",
    "كلاريتينيت_ديفيسيس_اوي_ديفيك": "claritynet.devices.away_device",
    "كلاريتينيت_ديفيسيس_ديسكريب": "claritynet.devices.describe",
    "كلاريتينيت_ديفيسيس_سيستيم_جويس": "claritynet.devices.system_guess",
    "كلاريتينيت_ستور_ستور": "claritynet.store.Store",
    "كلاريتينيت_ستور_ستور_اسم": "claritynet.store.Store.name",
    "كلاريتينيت_ستور_ستور_امسح": "claritynet.store.Store.clear",
    "كلاريتينيت_ستور_ستور_اوي": "claritynet.store.Store.away",
    "كلاريتينيت_ستور_ستور_جلب": "claritynet.store.Store.get",
    "كلاريتينيت_ستور_ستور_حدّث": "claritynet.store.Store.update",
    "كلاريتينيت_ستور_ستور_حمّل": "claritynet.store.Store.load",
    "كلاريتينيت_ستور_ستور_ريسينت": "claritynet.store.Store.recent",
    "كلاريتينيت_ستور_ستور_ساف": "claritynet.store.Store.save",
    "كلاريتينيت_ستور_ستور_سين": "claritynet.store.Store.seen",
    "كلاريتينيت_ستور_ستور_فاكتس": "claritynet.store.Store.facts",
    "كلاريتينيت_ستور_ستور_فلوش": "claritynet.store.Store.flush",
    "كلاريتينيت_ستور_ستور_فورجيت": "claritynet.store.Store.forget",
    "كلاريتينيت_ستور_ستور_كونفيجور": "claritynet.store.Store.configure",
    "كلاريتينيت_ستور_ستور_هيرد": "claritynet.store.Store.heard",
    "كلاريتينيت_ستور_ينتيرنيت_تارجيت": "claritynet.store.internet_target",
    "كلاريتينيت_سكانير_انسوير": "claritynet.scanner.answer",
    "كلاريتينيت_سكانير_جد_نيتورك": "claritynet.scanner.find_network",
    "كلاريتينيت_سكانير_سكانير": "claritynet.scanner.Scanner",
    "كلاريتينيت_سكانير_سكانير_بدء": "claritynet.scanner.Scanner.start",
    "كلاريتينيت_سكانير_سكانير_جد": "claritynet.scanner.Scanner.find",
    "كلاريتينيت_سكانير_سكانير_ستشيدول": "claritynet.scanner.Scanner.schedule",
    "كلاريتينيت_سكانير_سكانير_سنابشوت": "claritynet.scanner.Scanner.snapshot",
    "كلاريتينيت_سكانير_سكانير_شغّل": "claritynet.scanner.Scanner.run",
    "كلاريتينيت_سكانير_سكانير_ليستين": "claritynet.scanner.Scanner.listen",
    "كلاريتينيت_سكانير_نوت_راوند": "claritynet.scanner.note_round",
    "كلاريتينيت_سيرفير_اقرأ_ويب": "claritynet.server.read_web",
    "كلاريتينيت_سيرفير_باج_فور": "claritynet.server.page_for",
    "كلاريتينيت_سيرفير_برينت_ديفيسيس": "claritynet.server.print_devices",
    "كلاريتينيت_سيرفير_بورت_انسويرس": "claritynet.server.port_answers",
    "كلاريتينيت_سيرفير_داشبورد_سيرفير": "claritynet.server.DashboardServer",
    "كلاريتينيت_سيرفير_داشبورد_سيرفير_سيرفير_بيند": "claritynet.server.DashboardServer.server_bind",
    "كلاريتينيت_سيرفير_فاليد_مفتاح": "claritynet.server.valid_key",
    "كلاريتينيت_سيرفير_هاندلير": "claritynet.server.Handler",
    "كلاريتينيت_سيرفير_هاندلير_افتح_عند": "claritynet.server.Handler.open_on",
    "كلاريتينيت_سيرفير_هاندلير_اقرأ_بودي": "claritynet.server.Handler.read_body",
    "كلاريتينيت_سيرفير_هاندلير_امسح": "claritynet.server.Handler.clear",
    "كلاريتينيت_سيرفير_هاندلير_بودي": "claritynet.server.Handler.body",
    "كلاريتينيت_سيرفير_هاندلير_بينج": "claritynet.server.Handler.ping",
    "كلاريتينيت_سيرفير_هاندلير_تشانج": "claritynet.server.Handler.change",
    "كلاريتينيت_سيرفير_هاندلير_جد": "claritynet.server.Handler.find",
    "كلاريتينيت_سيرفير_هاندلير_دو_GET": "claritynet.server.Handler.do_GET",
    "كلاريتينيت_سيرفير_هاندلير_دو_POST": "claritynet.server.Handler.do_POST",
    "كلاريتينيت_سيرفير_هاندلير_ريبلي": "claritynet.server.Handler.reply",
    "كلاريتينيت_سيرفير_هاندلير_ستارتوب": "claritynet.server.Handler.startup",
    "كلاريتينيت_سيرفير_هاندلير_سجل_ميساج": "claritynet.server.Handler.log_message",
    "كلاريتينيت_سيرفير_هاندلير_سكان_نو": "claritynet.server.Handler.scan_now",
    "كلاريتينيت_سيرفير_هاندلير_سيتينجس": "claritynet.server.Handler.settings",
    "كلاريتينيت_سيرفير_هاندلير_سيند_جسون": "claritynet.server.Handler.send_json",
    "كلاريتينيت_سيرفير_هاندلير_سيند_حالة": "claritynet.server.Handler.send_state",
    "كلاريتينيت_سيرفير_هاندلير_لوكال_فقط": "claritynet.server.Handler.local_only",
    "كلاريتينيت_سيرفير_هاندلير_ماكيرس": "claritynet.server.Handler.makers",
    "كلاريتينيت_سيرفير_هاندلير_يب_من": "claritynet.server.Handler.ip_of",
    "كلاريتينيت_سيستيم_افتراضي_جاتيويس": "claritynet.system.default_gateways",
    "كلاريتينيت_سيستيم_بارس_ارب": "claritynet.system.parse_arp",
    "كلاريتينيت_سيستيم_بارس_بينج": "claritynet.system.parse_ping",
    "كلاريتينيت_سيستيم_بارس_ونلين": "claritynet.system.parse_online",
    "كلاريتينيت_سيستيم_بارس_يبكونفيج": "claritynet.system.parse_ipconfig",
    "كلاريتينيت_سيستيم_بارس_يفكونفيج": "claritynet.system.parse_ifconfig",
    "كلاريتينيت_سيستيم_بينج": "claritynet.system.ping",
    "كلاريتينيت_سيستيم_سكان_خطأ": "claritynet.system.ScanError",
    "كلاريتينيت_سيستيم_شغّل": "claritynet.system.run",
    "كلاريتينيت_سيستيم_كنوك": "claritynet.system.knock",
    "كلاريتينيت_سيستيم_لوكال_يب": "claritynet.system.local_ip",
    "كلاريتينيت_سيستيم_لينك_نوع": "claritynet.system.link_type",
    "كلاريتينيت_سيستيم_لينوكس_راوتيس": "claritynet.system.linux_routes",
    "كلاريتينيت_سيستيم_ماسك_إلى_بريفيكس": "claritynet.system.mask_to_prefix",
    "كلاريتينيت_سيستيم_نودج": "claritynet.system.nudge",
    "كلاريتينيت_سيستيم_نورم_ماك": "claritynet.system.norm_mac",
    "كلاريتينيت_سيستيم_نيغباورس": "claritynet.system.neighbours",
    "كلاريتينيت_سيستيم_هل_بريفات_ماك": "claritynet.system.is_private_mac",
    "كلاريتينيت_سيستيم_هل_ديفيك_ماك": "claritynet.system.is_device_mac",
    "كلاريتينيت_سيستيم_وركير_عدد": "claritynet.system.worker_count",
    "كلاريتينيت_سيستيم_ونلين": "claritynet.system.online",
    "كلاريتينيت_سيستيم_ينتيرفاك_ديتيلس": "claritynet.system.interface_details",
    "كلاريتينيت_فيرسيون_نص": "claritynet.version_text",
    "كلاريتينيت_فيندورس_حمّل_فيندورس": "claritynet.vendors.load_vendors",
    "كلاريتينيت_فيندورس_دونلود_فيندورس": "claritynet.vendors.download_vendors",
    "كلاريتينيت_فيندورس_ذاكرة_مؤقتة_دير": "claritynet.vendors.cache_dir",
    "كلاريتينيت_فيندورس_فيندور_من": "claritynet.vendors.vendor_of",
    "كلاريتينيت_كلي_استدعاء": "claritynet.cli.call",
    "كلاريتينيت_كلي_افتح_رونينج": "claritynet.cli.open_running",
    "كلاريتينيت_كلي_بورت_نوع": "claritynet.cli.port_type",
    "كلاريتينيت_كلي_جد_رونينج": "claritynet.cli.find_running",
    "كلاريتينيت_كلي_ريكورديد_بورت": "claritynet.cli.recorded_port",
    "كلاريتينيت_كلي_ريميمبير_بورت": "claritynet.cli.remember_port",
    "كلاريتينيت_كلي_سوبنيت_نوع": "claritynet.cli.subnet_type",
    "كلاريتينيت_كلي_سيتينج_تشانجيس": "claritynet.cli.setting_changes",
    "كلاريتينيت_كلي_مين": "claritynet.cli.main",
    "كلاريتينيت_كلي_ينتيرنيت_نوع": "claritynet.cli.internet_type",
    "كلاريتينيت_ناميس_اسم_لوكوبس": "claritynet.names.NameLookups",
    "كلاريتينيت_ناميس_اسم_لوكوبس_انتظار": "claritynet.names.NameLookups.wait",
    "كلاريتينيت_ناميس_اسم_لوكوبس_بدء": "claritynet.names.NameLookups.start",
    "كلاريتينيت_ناميس_اسم_لوكوبس_بروس": "claritynet.names.NameLookups.browse",
    "كلاريتينيت_ناميس_اعكس_اسم": "claritynet.names.reverse_name",
    "كلاريتينيت_ناميس_اعكس_دنس": "claritynet.names.reverse_dns",
    "كلاريتينيت_ناميس_بارس_بتر": "claritynet.names.parse_ptr",
    "كلاريتينيت_ناميس_بارس_دهكب": "claritynet.names.parse_dhcp",
    "كلاريتينيت_ناميس_بارس_ريكوردس": "claritynet.names.parse_records",
    "كلاريتينيت_ناميس_بارس_نبستات": "claritynet.names.parse_nbstat",
    "كلاريتينيت_ناميس_بونجاور_ناميس": "claritynet.names.bonjour_names",
    "كلاريتينيت_ناميس_دنس_اقرأ_اسم": "claritynet.names.dns_read_name",
    "كلاريتينيت_ناميس_دنس_كويستيون": "claritynet.names.dns_question",
    "كلاريتينيت_ناميس_دنس_هيدير": "claritynet.names.dns_header",
    "كلاريتينيت_ناميس_دهكب_سيستيم": "claritynet.names.dhcp_system",
    "كلاريتينيت_ناميس_دهكب_ليستينير": "claritynet.names.DhcpListener",
    "كلاريتينيت_ناميس_دهكب_ليستينير_بدء": "claritynet.names.DhcpListener.start",
    "كلاريتينيت_ناميس_سدب_لوكاتيونس": "claritynet.names.ssdp_locations",
    "كلاريتينيت_ناميس_شورت_اسم": "claritynet.names.short_name",
    "كلاريتينيت_ناميس_مدنس_اسم": "claritynet.names.mdns_name",
    "كلاريتينيت_ناميس_مدنس_بروس": "claritynet.names.mdns_browse",
    "كلاريتينيت_ناميس_نيتبيوس_اسم": "claritynet.names.netbios_name",
    "كلاريتينيت_ناميس_وبنب_بروس": "claritynet.names.upnp_browse",
    "كلاريتينيت_ناميس_وبنب_ديسكريبتيون": "claritynet.names.upnp_description",
}

CLARITYNET_CONSTS = {
    "كلاريتينيت_اكتيونس_NO_نافذة": "claritynet.actions.NO_WINDOW",
    "كلاريتينيت_اكتيونس_افتراضي_PORT": "claritynet.actions.DEFAULT_PORT",
    "كلاريتينيت_اكتيونس_سيستيم": "claritynet.actions.SYSTEM",
    "كلاريتينيت_تري_IMAGE_ICON": "claritynet.tray.IMAGE_ICON",
    "كلاريتينيت_تري_LR_لودفرومفيل": "claritynet.tray.LR_LOADFROMFILE",
    "كلاريتينيت_تري_MF_سيباراتور": "claritynet.tray.MF_SEPARATOR",
    "كلاريتينيت_تري_NIF_ICON": "claritynet.tray.NIF_ICON",
    "كلاريتينيت_تري_NIF_TIP": "claritynet.tray.NIF_TIP",
    "كلاريتينيت_تري_NIF_ميساج": "claritynet.tray.NIF_MESSAGE",
    "كلاريتينيت_تري_NIM_ADD": "claritynet.tray.NIM_ADD",
    "كلاريتينيت_تري_NIM_احذف": "claritynet.tray.NIM_DELETE",
    "كلاريتينيت_تري_NIM_موديفي": "claritynet.tray.NIM_MODIFY",
    "كلاريتينيت_تري_SM_كسميكون": "claritynet.tray.SM_CXSMICON",
    "كلاريتينيت_تري_TPM_ريتورنكمد": "claritynet.tray.TPM_RETURNCMD",
    "كلاريتينيت_تري_TPM_ريغتبوتون": "claritynet.tray.TPM_RIGHTBUTTON",
    "كلاريتينيت_تري_TRAY_حدّث": "claritynet.tray.TRAY_UPDATE",
    "كلاريتينيت_تري_TRAY_ميساج": "claritynet.tray.TRAY_MESSAGE",
    "كلاريتينيت_تري_WM_CLOSE": "claritynet.tray.WM_CLOSE",
    "كلاريتينيت_تري_WM_NULL": "claritynet.tray.WM_NULL",
    "كلاريتينيت_تري_WM_ديستروي": "claritynet.tray.WM_DESTROY",
    "كلاريتينيت_تري_WM_ربوتونوب": "claritynet.tray.WM_RBUTTONUP",
    "كلاريتينيت_تري_WM_لبوتونوب": "claritynet.tray.WM_LBUTTONUP",
    "كلاريتينيت_تري_سيستيم": "claritynet.tray.SYSTEM",
    "كلاريتينيت_ستور_SAVE_EVERY": "claritynet.store.SAVE_EVERY",
    "كلاريتينيت_ستور_باسير_BY": "claritynet.store.PASSER_BY",
    "كلاريتينيت_ستور_سيسيون_DAYS": "claritynet.store.SESSION_DAYS",
    "كلاريتينيت_ستور_سيسيون_GAP": "claritynet.store.SESSION_GAP",
    "كلاريتينيت_ستور_هيستوري": "claritynet.store.HISTORY",
    "كلاريتينيت_ستور_يفينتس": "claritynet.store.EVENTS",
    "كلاريتينيت_سكانير_DEMO_FIND": "claritynet.scanner.DEMO_FIND",
    "كلاريتينيت_سكانير_FIND_EVERY": "claritynet.scanner.FIND_EVERY",
    "كلاريتينيت_سكانير_FIND_FOR": "claritynet.scanner.FIND_FOR",
    "كلاريتينيت_سكانير_FIND_ميسيس": "claritynet.scanner.FIND_MISSES",
    "كلاريتينيت_سكانير_JOIN_SCAN_GAP": "claritynet.scanner.JOIN_SCAN_GAP",
    "كلاريتينيت_سكانير_MAX_ادريسيس": "claritynet.scanner.MAX_ADDRESSES",
    "كلاريتينيت_سكانير_SAVE_EVERY": "claritynet.scanner.SAVE_EVERY",
    "كلاريتينيت_سكانير_سيستيم": "claritynet.scanner.SYSTEM",
    "كلاريتينيت_سكانير_ينتيرنيت_WAIT": "claritynet.scanner.INTERNET_WAIT",
    "كلاريتينيت_سيرفير_MAX_BODY": "claritynet.server.MAX_BODY",
    "كلاريتينيت_سيرفير_MAX_READ": "claritynet.server.MAX_READ",
    "كلاريتينيت_سيرفير_هاندلير_ونريدابل": "claritynet.server.Handler.UNREADABLE",
    "كلاريتينيت_سيستيم_IPV4": "claritynet.system.IPV4",
    "كلاريتينيت_سيستيم_MAX_ادريسيس": "claritynet.system.MAX_ADDRESSES",
    "كلاريتينيت_سيستيم_NO_نافذة": "claritynet.system.NO_WINDOW",
    "كلاريتينيت_سيستيم_سيستيم": "claritynet.system.SYSTEM",
    "كلاريتينيت_فيندورس_سيستيم": "claritynet.vendors.SYSTEM",
    "كلاريتينيت_فيندورس_فيندور_URL": "claritynet.vendors.VENDOR_URL",
    "كلاريتينيت_كلي_MAX_ادريسيس": "claritynet.cli.MAX_ADDRESSES",
    "كلاريتينيت_كلي_افتراضي_PORT": "claritynet.cli.DEFAULT_PORT",
    "كلاريتينيت_كلي_سيستيم": "claritynet.cli.SYSTEM",
    "كلاريتينيت_ناميس_DHCP_كوكي": "claritynet.names.DHCP_COOKIE",
    "كلاريتينيت_ناميس_M_سيرتش": "claritynet.names.M_SEARCH",
    "كلاريتينيت_ناميس_نبستات": "claritynet.names.NBSTAT",
}

IMPORT_MODULES = ['claritynet', 'claritynet.actions', 'claritynet.cli', 'claritynet.devices', 'claritynet.names', 'claritynet.scanner', 'claritynet.server', 'claritynet.store', 'claritynet.system', 'claritynet.tray', 'claritynet.vendors']
IMPORT_CHECK = r"(?<![\w.])(?:claritynet)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLARITYNET_HELP = [
    "# claritynet - مكتبة claritynet للغة APL",
]

_CLARITYNET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _claritynet_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLARITYNET_CONSTS:
        return CLARITYNET_CONSTS[word]
    if word in CLARITYNET_FUNCS:
        return CLARITYNET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLARITYNET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLARITYNET_TOKEN.sub(_claritynet_replace, text)
