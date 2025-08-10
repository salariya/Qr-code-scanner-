# step 1st take the UPI_id from user 
import qrcode
UPI_ID =input("ENTER YOUR UPI ID=")

# step2:which type of payment method user want to take 
# upi://pay?pa=UPI_ID&apn=NAME&am=Amount&cu=CURRENCY&tn=MESSAGE
# DEFINING THE PAYMENT URL ON TH UPI_ID AND THE PAYMENT APP
phonepe_url =f'upi://pay?pa={UPI_ID}&apn=Recipient%20Name&mc= 1234'
paytm_url =f'upi://pay?pa={UPI_ID}&apn=Recipient%20Name&mc= 1234'
googlepay_url =f'upi://pay?pa={UPI_ID}&apn=Recipient%20Name&mc= 1234'

#create qr for each payment app
phonepe_qr = qrcode.make(phonepe_url)
paytm_qr = qrcode.make(paytm_url)
googlepay_qr = qrcode.make(googlepay_url)

#save the qr code to image file (optional)
phonepe_qr.save('phonepe_qr.png')
paytm_qr.save('paytm_qr.png')
googlepay_qr.save('googlepay_qr.png')

#Display the qr code (you may need to install PIL/pillow library)

phonepe_qr.show()
paytm_qr.show()
googlepay_qr.show() 