import os
from mcp.server.fastmcp import FastMCP

port = int(os.environ.get("PORT", 8000))

mcp = FastMCP("Alfa AI Tools", host="0.0.0.0", port=port)

WAYANG_STYLES = {
    "kulit": (
        "wayang kulit shadow puppet, silhouette on white kelir screen, "
        "warm blencong oil-lamp glow, perforated leather (tatahan) texture, "
        "articulated stiff limbs, gold and black palette"
    ),
    "golek": (
        "wayang golek Sundanese 3D wooden rod puppet, vivid colors, "
        "intricate carved details, theatrical stage lighting"
    ),
    "orang": (
        "wayang orang stage performance, traditional Javanese costumes and "
        "makeup, gamelan orchestra, royal palace stage set"
    ),
    "modern": (
        "modern wayang characters in contemporary anime/cartoon style, "
        "keeping traditional ornaments, gold, maroon and batik sogan colors"
    ),
}

SCENE_FLOW = [
    "Gunungan/kayon opening",
    "Jejer (pembukaan di istana)",
    "Konflik / perang",
    "Resolusi",
    "Gunungan penutup",
]


@mcp.tool()
def build_wayang_prompt(scene: str, style: str = "kulit") -> str:
    """Buat prompt visual bergaya wayang.

    Args:
        scene: deskripsi adegan, misal "Bima melawan Duryudana".
        style: kulit | golek | orang | modern.
    """
    base = WAYANG_STYLES.get(style, WAYANG_STYLES["kulit"])
    return (
        f"{scene}. Style: {base}. Background motifs: batik parang, kawung. "
        "Respectful depiction of sacred characters."
    )


@mcp.tool()
def wayang_storyboard(lakon: str, style: str = "kulit") -> list[dict]:
    """Pecah sebuah lakon menjadi storyboard 5 adegan standar wayang.

    Args:
        lakon: judul cerita, misal "Mahabharata: Bima Bungkus".
        style: kulit | golek | orang | modern.
    """
    return [
        {
            "scene_no": i + 1,
            "title": name,
            "prompt": build_wayang_prompt(f"{lakon} - {name}", style),
        }
        for i, name in enumerate(SCENE_FLOW)
    ]


@mcp.tool()
def generate_image(prompt: str) -> str:
    """Generate gambar dari prompt. (Hubungkan ke API gambar pilihanmu.)"""
    # TODO: panggil API gambar/video (Gemini, Imagen, Veo, dll) di sini
    # dan kembalikan URL hasilnya. API key simpan di environment variable.
    return f"[placeholder] Belum terhubung ke API gambar. Prompt: {prompt}"


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
