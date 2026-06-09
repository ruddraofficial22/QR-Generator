import qrcode
qr = qrcode.QRCode(version=1,
                   error_correction=qrcode.constants.ERROR_CORRECT_L,
                   box_size=50,
                   border=5)

qr.add_data("Small beginnings create great outcomes")
qr.make(fit = True)

img = qr.make_image(fill_colour = "black", black_colour ="white")
img.save("QR.png")