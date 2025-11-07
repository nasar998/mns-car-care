from flask import Flask, request
import smtplib
from email.mime.text import MIMEText

app = Flask(__name__)

@app.route('/send_email', methods=['POST'])
def send_email():
    try:
        name = request.form['name']
        email = request.form['email']
        mobile = request.form['mobile']
        service = request.form['service']
        date = request.form['date']

        # Message to MNS Car Care (admin)
        admin_msg = f"""
        New Booking Request from MNS Car Care Website:

        Name: {name}
        Email: {email}
        Mobile: {mobile}
        Service: {service}
        Preferred Date: {date}
        """

        admin_email = MIMEText(admin_msg)
        admin_email['Subject'] = "New Booking - MNS Car Care"
        admin_email['From'] = "mnscarcare1@gmail.com"
        admin_email['To'] = "mnscarcare1@gmail.com"

        # Confirmation message to customer
        customer_msg = f"""
        Hello {name},

        Thank you for booking your car service with MNS Car Care! 🚗✨

        Here are your booking details:
        ----------------------------
        Service Type: {service}
        Date: {date}
        Mobile: {mobile}

        Our team will contact you shortly to confirm your appointment.

        Regards,  
        MNS Car Care Team  
        mnscarcare1@gmail.com
        """

        customer_email = MIMEText(customer_msg)
        customer_email['Subject'] = "Booking Confirmation - MNS Car Care"
        customer_email['From'] = "mnscarcare1@gmail.com"
        customer_email['To'] = email

        # Connect to Gmail SMTP
        print("📧 Connecting to Gmail SMTP server...")
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        print("🔑 Logging in...")
        server.login("mnscarcare1@gmail.com", "wrdu zpsy wfqd edon")  # your app password
        print("✉️ Sending emails...")

        # Send both emails
        server.send_message(admin_email)
        server.send_message(customer_email)
        server.quit()

        print("✅ Emails sent successfully!")
        return "✅ Booking confirmed and emails sent!"
    except Exception as e:
        print(f"❌ Error: {e}")
        return f"❌ Error: {e}"

if __name__ == '__main__':
    app.run(debug=True)
