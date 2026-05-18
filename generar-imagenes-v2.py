import requests
import time
import os

API_KEY = "2becf379-e12e-4be2-a265-e07cf1103374"
OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__)) + "/img"
os.makedirs(OUTPUT_DIR, exist_ok=True)

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# Estilo base: tapa pequeña real con jarra al lado
TAPA_STYLE = (
    "beside a frosty cold beer jug with heavy condensation, "
    "dark rustic bar counter, warm amber candlelight, "
    "professional menu photography, dark moody background, "
    "casual tapas bar presentation, appetizing, real food, "
    "cinematic shallow depth of field"
)

# Estilo legendario: épico, impresionante, wow
LEGEND_STYLE = (
    "dramatic cinematic food photography, dark moody atmosphere, "
    "epic lighting with golden highlights, smoke and steam, "
    "professional high-end restaurant photography, "
    "dark background, 8k ultra sharp, mouth-watering, "
    "award winning food photo, dramatic shadows"
)

NUEVAS_TAPAS = [
    {
        "nombre": "gambas-ajillo",
        "prompt": (
            "Small clay cazuela with sizzling garlic prawns (gambas al ajillo), "
            "bubbling hot olive oil with garlic slices and chili flakes, "
            "dramatic steam and sizzle, prawns bright pink and juicy, "
            "rustic casual bar presentation, "
            f"{TAPA_STYLE}"
        )
    },
    {
        "nombre": "boquerones-fritos",
        "prompt": (
            "Small plate of crispy fried whole anchovies (boquerones fritos), "
            "golden and crunchy, served in a simple white paper cone or small ceramic dish, "
            "lemon wedge on the side, light steam, "
            "rustic casual tapas bar style, not fancy, real food, "
            f"{TAPA_STYLE}"
        )
    },
    {
        "nombre": "mejillones-escabeche",
        "prompt": (
            "Small dish of Chilean mussels (choritos/mejillones) in escabeche sauce, "
            "glistening in olive oil and vinegar marinade, "
            "rustic ceramic bowl, parsley garnish, "
            "casual authentic tapas presentation, "
            f"{TAPA_STYLE}"
        )
    },
    {
        "nombre": "pimientos-rellenos",
        "prompt": (
            "Two small roasted red piquillo peppers stuffed with cream cheese and tuna, "
            "glistening with olive oil, vibrant red color, "
            "simple white ceramic plate, fresh herb garnish, "
            "casual tapas bar, real food not overly stylized, "
            f"{TAPA_STYLE}"
        )
    },
    {
        "nombre": "morcilla-huevo",
        "prompt": (
            "Sliced blood sausage (morcilla) with a fried quail egg on top, "
            "sizzling in a small iron skillet, yolk slightly runny, "
            "caramelized onions, rustic presentation, steam rising, "
            "authentic bar tapa, not fancy, delicious looking, "
            f"{TAPA_STYLE}"
        )
    },
    {
        "nombre": "albondigas-salsa",
        "prompt": (
            "Small clay pot with 4 meatballs in rich tomato sauce (albondigas), "
            "bubbling sauce, steam rising, melted cheese on top, "
            "rustic casual tapas bar presentation, bread on the side, "
            "real comfort food, authentic, "
            f"{TAPA_STYLE}"
        )
    },
]

MENU_LEGENDARIO = [
    {
        "nombre": "legend-tabla-conquistador",
        "prompt": (
            "Massive epic sharing board 'The Conquistador': "
            "whole grilled octopus tentacles, Chilean chorizo, aged cheeses, "
            "serrano ham, roasted peppers, olives, honeycomb, rustic bread, "
            "dramatic overhead shot with golden candle light and smoke, "
            "fits 4-6 people, overwhelming abundance, epic presentation, "
            f"{LEGEND_STYLE}"
        )
    },
    {
        "nombre": "legend-pulpo-entero",
        "prompt": (
            "Whole grilled octopus dramatically plated on a large dark stone slab, "
            "charred and glistening, dramatic smoke rising from the hot surface, "
            "pebre sauce in a rustic bowl beside it, lemon, micro herbs, "
            "epic dramatic lighting, cinematic, restaurant hero shot, "
            f"{LEGEND_STYLE}"
        )
    },
    {
        "nombre": "legend-jarra-tapas",
        "prompt": (
            "Hero shot: large frosty 1-liter beer jug center frame with heavy condensation, "
            "surrounded by 3 small tapas plates: croquetas, patatas bravas, pan con tomate, "
            "all steaming and freshly made, "
            "dark bar counter, warm amber back lighting creating halos, "
            "dramatic shadows, cinematic, the perfect bar moment captured, "
            f"{LEGEND_STYLE}"
        )
    },
    {
        "nombre": "legend-parrilla-noche",
        "prompt": (
            "Live fire grill at night in a dark kitchen: "
            "octopus and chorizo sizzling on charcoal grill, "
            "dramatic fire flames visible, smoke rising, "
            "ember glow lighting the food from below, "
            "cinematic chef's view, dark moody, powerful and raw, "
            f"{LEGEND_STYLE}"
        )
    },
    {
        "nombre": "legend-boca-chueca-signature",
        "prompt": (
            "Signature dish 'El Boca Chueca': "
            "large clay cazuela with slow-cooked Chilean beef mechada, "
            "topped with a crispy croqueta, fresh pebre salsa and micro herbs, "
            "dramatic steam cloud rising from the hot dish, "
            "dark background, single dramatic spotlight, "
            "fine casual dining, impressive but real, "
            f"{LEGEND_STYLE}"
        )
    },
]

def generar(item, width=768, height=512):
    path = f"{OUTPUT_DIR}/{item['nombre']}.jpg"
    if os.path.exists(path):
        print(f"[EXISTE] {item['nombre']}")
        return path

    print(f"[GEN] {item['nombre']}...")

    r = requests.post(
        "https://cloud.leonardo.ai/api/rest/v1/generations",
        headers=HEADERS,
        json={
            "prompt": item["prompt"],
            "modelId": "b24e16ff-06e3-43eb-8d33-4416c2d75876",
            "width": width,
            "height": height,
            "num_images": 1,
            "guidance_scale": 8,
            "negative_prompt": (
                "text, watermark, logo, blurry, distorted, cartoon, illustration, "
                "painting, low quality, overexposed, flat, bright background, "
                "white background, stock photo, raw ingredients only, overly stylized"
            )
        }
    )

    if r.status_code != 200:
        print(f"  ERROR {r.status_code}: {r.text[:200]}")
        return None

    gen_id = r.json()["sdGenerationJob"]["generationId"]
    print(f"  ID: {gen_id}")

    for i in range(24):
        time.sleep(5)
        r2 = requests.get(
            f"https://cloud.leonardo.ai/api/rest/v1/generations/{gen_id}",
            headers=HEADERS
        )
        gen = r2.json().get("generations_by_pk", {})
        status = gen.get("status", "")
        print(f"  [{i+1}] {status}")

        if status == "COMPLETE":
            imgs = gen.get("generated_images", [])
            if imgs:
                img_bytes = requests.get(imgs[0]["url"]).content
                with open(path, "wb") as f:
                    f.write(img_bytes)
                print(f"  GUARDADA: {path}")
                return path
            break
        elif status == "FAILED":
            print(f"  FALLO")
            break
    return None

print("=== NUEVAS TAPAS ===")
for item in NUEVAS_TAPAS:
    generar(item, 768, 512)
    time.sleep(2)

print("\n=== MENU LEGENDARIO ===")
for item in MENU_LEGENDARIO:
    # Legendario en formato mas panoramico
    generar(item, 1024, 576)
    time.sleep(2)

print("\n=== LISTO ===")
