#qr code
import qrcode
url=input("Enter the URL: ").strip()
filepath=r"C:\\Users\\ADMIN\\Desktop\\QRcode.png"
qr=qrcode.QRCode()
qr.add_data(url)
img=qr.make_image()
img.save(filepath)
print("QR code generated and saved ") 