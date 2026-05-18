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

BASE_STYLE = (
    "next to a frosty cold beer jug with heavy condensation dripping, "
    "dark rustic wooden bar counter, moody amber lighting, "
    "professional food photography, dark background, cinematic, "
    "8k resolution, shallow depth of field, bokeh"
)

IMAGENES = [
    {
        "nombre": "papas-rusticas-merken",
        "prompt": (
            "Rustic golden crispy potatoes in a dark cast iron skillet, "
            "steam rising dramatically from the hot surface, "
            "sprinkled with red merken chili flakes and dried oregano, "
            "visible heat vapor and smoke from the sizzling dish, "
            f"{BASE_STYLE}"
        )
    },
    {
        "nombre": "croquetas-mechada",
        "prompt": (
            "Six golden crispy beef croquetas on a dark slate plate, "
            "one broken open showing creamy pulled beef filling inside, "
            "steam rising from the freshly fried croquetas, "
            "chipotle dipping sauce on the side, "
            f"{BASE_STYLE}"
        )
    },
    {
        "nombre": "pan-tomate-merken",
        "prompt": (
            "Thick toasted rustic bread slices with crushed tomato rubbed on top, "
            "drizzled with olive oil, red merken chili flakes sprinkled over, "
            "warm from the grill with light steam, vibrant red tomato juices, "
            "dark slate serving board, "
            f"{BASE_STYLE}"
        )
    },
    {
        "nombre": "pulpo-brasa",
        "prompt": (
            "Grilled octopus tentacles beautifully charred on a dark ceramic plate, "
            "smoke and steam rising from the hot grill marks, "
            "fresh Chilean pebre salsa (tomato, cilantro, chili) on the side, "
            "lemon wedge, drizzle of olive oil catching the light, "
            f"{BASE_STYLE}"
        )
    },
    {
        "nombre": "patatas-bravas",
        "prompt": (
            "Crispy golden patatas bravas in a terracotta bowl, "
            "spicy red brava sauce and white aioli generously drizzled, "
            "steam rising from the hot potatoes, "
            "sprinkle of paprika and fresh parsley, "
            f"{BASE_STYLE}"
        )
    },
    {
        "nombre": "tabla-quesos-cecinas",
        "prompt": (
            "Artisan wooden charcuterie board with Chilean mountain cheeses, "
            "sliced longaniza sausage, thinly sliced serrano ham, "
            "green and black olives, honey drizzle, rustic crackers and bread, "
            "warm golden candlelight atmosphere, "
            f"{BASE_STYLE}"
        )
    },
    {
        "nombre": "tabla-mariscos",
        "prompt": (
            "Fresh Chilean seafood platter on dark slate board: "
            "prawns, mussels, scallops with steam rising, "
            "lemon halves, garlic aioli, micro herbs garnish, "
            "dramatic steam and condensation, coastal premium presentation, "
            f"{BASE_STYLE}"
        )
    },
    {
        "nombre": "tabla-vegetariana",
        "prompt": (
            "Beautiful vegetarian mezze board: charred roasted vegetables, "
            "creamy hummus with olive oil pool, fresh goat cheese, "
            "cherry tomatoes, warm pita bread with steam rising, "
            "colorful and vibrant, "
            f"{BASE_STYLE}"
        )
    },
    {
        "nombre": "tortilla-papas-chilota",
        "prompt": (
            "Thick Spanish omelette (tortilla) with native Chilean Chiloe potatoes, "
            "golden exterior, soft egg interior visible in a cut slice, "
            "steam rising from the freshly cooked tortilla, "
            "caramelized onions visible, rustic cast iron pan presentation, "
            f"{BASE_STYLE}"
        )
    },
    {
        "nombre": "chorizo-sidra",
        "prompt": (
            "Sliced Spanish chorizo sausage sizzling in apple cider sauce, "
            "dramatic steam and bubbles visible, rich red color, "
            "served in a clay cazuela dish, "
            "rustic bread on the side, "
            f"{BASE_STYLE}"
        )
    },
    {
        "nombre": "humita-frita",
        "prompt": (
            "Golden fried Chilean humita (corn tamale) cut open showing tender corn inside, "
            "crispy golden exterior with visible steam rising, "
            "creamy roasted garlic aioli in a small bowl beside it, "
            "fresh herbs garnish, "
            f"{BASE_STYLE}"
        )
    },
    {
        "nombre": "jarra-hero",
        "prompt": (
            "Large frosty 1-liter beer jug filled with golden amber lager, "
            "heavy condensation and water droplets streaming down the glass, "
            "foam crown at the top, ice cold temperature visible, "
            "dark bar counter, warm amber backlight creating a halo effect, "
            "cinematic moody atmosphere, professional bar photography, "
            "dark background, 8k, cinematic lighting"
        )
    },
]

def generar(item):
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
            "width": 768,
            "height": 512,
            "num_images": 1,
            "guidance_scale": 8,
            "negative_prompt": (
                "text, watermark, logo, blurry, distorted, cartoon, illustration, "
                "drawing, painting, low quality, overexposed, flat lighting, raw ingredients"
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
            print(f"  FALLO generacion")
            break

    return None

resultados = {}
for item in IMAGENES:
    resultado = generar(item)
    resultados[item["nombre"]] = "OK" if resultado else "ERROR"
    time.sleep(2)

print("\n=== RESUMEN ===")
for nombre, res in resultados.items():
    print(f"  {res} {nombre}")
