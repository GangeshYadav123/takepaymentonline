import qrcode
#TAke payment online
upi_id = input("Enter your UPI ID: ")

#upi://pay?pa=UPI_ID&pn=NAME&am=AMOUNT&cu=CURRENCY
#you can modify these url based on the payment apps you want to support

phone_url=f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234"
paytm_url=f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234"
googlepay_url=f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234"

#create qr code for each payment app
phonepe_qr=qrcode.make(phone_url)
paytm_qr=qrcode.make(paytm_url)
googlepay_qr=qrcode.make(googlepay_url)

#save the QR CODE images
phonepe_qr.save("phonepe_qr.png")
paytm_qr.save("paytm_qr.png")
googlepay_qr.save("googlepay_qr.png")

#Display the QR code s(you may need to install PIL/Pillow Library)
phonepe_qr.show()
paytm_qr.show()
googlepay_qr.show()
