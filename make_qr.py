import qrcode
from qrcode.constants import ERROR_CORRECT_H

def make_qr_transparent(url, output="qr.png"):
    qr = qrcode.QRCode(
        error_correction=ERROR_CORRECT_H,
        box_size=12,  # taille du QR (augmente si tu veux plus grand)
        border=4      # marge autour (minimum 4 conseillé)
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(
        fill_color="white",       # couleur du QR
        back_color="transparent"  # fond transparent
    ).convert("RGBA")

    img.save(output)
    print(f"✅ QR généré : {output}")

if __name__ == "__main__":
    make_qr_transparent("https://www.instagram.com/brain_dead_games",
                        "qr_instagram.png")
