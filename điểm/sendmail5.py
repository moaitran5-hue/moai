import smtplib
from dotenv import load_dotenv

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
import json
from jinja2 import Template

load_dotenv('gmail.env')

template_str = open('điểm/emails_template/html_template/tuyensinh_email.html', encoding= 'utf-8').read()
template = Template(template_str)

def load_user(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        print('Không tìm thấy file')
        return[]
    
receiver = load_user('E:/lv2.uy.modul3/điểm/tuyensinh.json')

sender = os.getenv('FROM_EMAIL')
password = os.getenv('APP_PASSWORD')
subject =os.getenv('SUBJECT')

if receiver:
    for load_data in receiver:
        email_html_content = template.render(**load_data)
        receivers = load_data['email']

        if not receivers:
            print('Không tìm thấy email')
            continue

        msg = MIMEMultipart('alternative')
        msg['Subject'] = subject
        msg['From'] = sender
        msg['To'] = receivers

#Thêm nội dung html
        part_html = MIMEText(email_html_content, 'html')
        msg.attach(part_html)

#Gửi mail
        try:
            with smtplib.SMTP('smtp.gmail.com', 587) as server:
                server.starttls()
                server.login(sender, password)
                server.sendmail(sender, receivers, msg.as_string())
                print('Email gửi thông cong{receivers}')
        except Exception as e:
            print('Lỗi gửi email cho ai đó{receivers}',e)