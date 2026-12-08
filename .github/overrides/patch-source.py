from pathlib import Path
import base64
from PIL import Image

ROOT = Path(".")
SRC = ROOT / "app-source"

def replace_once(path, old, new):
    file = SRC / path
    data = file.read_text(encoding="utf-8")
    count = data.count(old)
    if count != 1:
        raise SystemExit(f"Expected one patch anchor in {path}; found {count}")
    file.write_text(data.replace(old, new), encoding="utf-8")

# The original login screen is intentionally not edited.
replace_once(
    "app/(tabs)/_layout.tsx",
    'const selected = activeSection === tab.key || (user.role === "owner" && activeSection === "reports" && tab.key === "more");',
    'const selected = activeSection === tab.key || (user.role === "owner" && (activeSection === "reports" || activeSection === "customers" || activeSection === "more") && tab.key === "more");',
)
replace_once(
    "components/barbs/booking.tsx",
    '    setTime("");\n    onFinished?.();\n',
    '    setTime("");\n    if (rescheduleAppointment) onFinished?.();\n',
)
replace_once(
    "components/barbs/home.tsx",
    'import { Pressable, ScrollView, StyleSheet, Switch, Text, View } from "react-native";',
    'import { Image, Pressable, ScrollView, StyleSheet, Switch, Text, View } from "react-native";',
)
replace_once(
    "components/barbs/home.tsx",
    '      <View style={{ flex: 1 }}>\n        <Text style={styles.eyebrow}>BARBS THE BARBER · IBADAN</Text>',
    '      <Image source={require("@/assets/images/barbs-logo.jpg")} style={styles.brandLogo} resizeMode="cover" />\n      <View style={{ flex: 1 }}>\n        <Text style={styles.eyebrow}>BARBS THE BARBER</Text>',
)
replace_once(
    "components/barbs/home.tsx",
    '  header: { flexDirection: "row", alignItems: "center", gap: 9, paddingBottom: 5 },',
    '  header: { flexDirection: "row", alignItems: "center", gap: 9, paddingBottom: 5 },\n  brandLogo: { width: 42, height: 42, borderRadius: 12, backgroundColor: C.ink, borderWidth: 1, borderColor: C.border },',
)
replace_once(
    "app.config.ts",
    'const rawBundleId = "space.manus.barbsapp.t149999866018183";',
    'const rawBundleId = "com.barbsthebarber.app";',
)
replace_once(
    "app.config.ts",
    'const schemeFromBundleId = `manus${timestamp}`;',
    'const schemeFromBundleId = "barbsbarber";',
)
replace_once(
    "app.config.ts",
    '  icon: "./assets/images/icon.png",',
    '  icon: "./assets/images/barbs-logo.jpg",',
)
replace_once(
    "app.config.ts",
    '      backgroundColor: "#E6F4FE",\n      foregroundImage: "./assets/images/android-icon-foreground.png",\n      backgroundImage: "./assets/images/android-icon-background.png",\n      monochromeImage: "./assets/images/android-icon-monochrome.png",',
    '      backgroundColor: "#080808",\n      foregroundImage: "./assets/images/barbs-logo.jpg",',
)
replace_once(
    "app.config.ts",
    '        image: "./assets/images/splash-icon.png",',
    '        image: "./assets/images/barbs-logo.jpg",',
)
replace_once(
    "app.config.ts",
    '        backgroundColor: "#ffffff",\n        dark: {\n          backgroundColor: "#000000",',
    '        backgroundColor: "#080808",\n        dark: {\n          backgroundColor: "#080808",',
)

# Copy and normalize the approved logo to a baseline JPEG; Expo's icon processor
# does not handle this progressive source JPEG reliably.
logo_b64 = ROOT / "brand" / "barbs-logo.jpg.b64"
logo_path = SRC / "assets" / "images" / "barbs-logo.jpg"
logo_path.parent.mkdir(parents=True, exist_ok=True)
logo_path.write_bytes(base64.b64decode(logo_b64.read_text(encoding="ascii")))
with Image.open(logo_path) as source_image:
    image = source_image.convert("RGB")
    normalized = logo_path.with_name("barbs-logo-normalized.jpg")
    image.save(normalized, format="JPEG", quality=88, optimize=True, progressive=False, subsampling=1)
normalized.replace(logo_path)
