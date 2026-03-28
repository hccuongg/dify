import logging
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from flask import Flask
from configs import dify_config

logger = logging.getLogger(__name__)


class Mail:
    def __init__(self):
        # Khởi tạo giả để bypass hệ thống config mặc định của Dify
        self._inited = True

    def is_inited(self) -> bool:
        return True

    def init_app(self, app: Flask):
        pass

    def send(self, to: str, subject: str, html: str, from_: str | None = None):
        # --- CHIẾN THUẬT SỬA LINK CHO UNMASK-AI ---
        logger.info("--- UNMASK-AI: DANG KIEM TRA NOI DUNG MAIL ---")

        # 1. Sửa lỗi link bắt đầu bằng dấu gạch chéo hoặc http:///
        if "/activate?token=" in html or "http:///" in html:
            logger.info(
                "--- UNMASK-AI: DA TIM THAY LINK LOI, TIEN HANH SUA THANH LOCALHOST:3000 ---"
            )

            # Thay thế các trường hợp link bị hỏng phổ biến
            html = html.replace(
                'href="/activate', 'href="http://localhost/activate'
            )
            html = html.replace("http:///activate", "http://localhost/activate")
            html = html.replace(
                "http:///invitation", "http://localhost/invitation"
            )

            # Đảm bảo hiển thị text trong mail cũng chuẩn
            html = html.replace(">/activate", ">http://localhost/activate")

        try:
            # Thiết lập nội dung Email
            msg = MIMEMultipart()
            msg["Subject"] = subject
            msg["From"] = from_ or "UnmaskAI <cuonghc.hust@gmail.com>"
            msg["To"] = to
            msg.attach(MIMEText(html, "html"))

            # Gửi qua Gmail SMTP Server
            # App Password của bạn: scklvizaaxhqzkxt
            with smtplib.SMTP("smtp.gmail.com", 587, timeout=15) as server:
                server.starttls()
                server.login("cuonghc.hust@gmail.com", "scklvizaaxhqzkxt")
                server.send_message(msg)

            logger.info(f"--- UNMASK-AI: GUI MAIL THANH CONG DEN {to} ---")
        except Exception as e:
            logger.error(f"--- UNMASK-AI: LOI GUI MAIL: {str(e)} ---")


def is_enabled() -> bool:
    # Luôn bật để không phụ thuộc vào .env
    return True


def init_app(app: Flask):
    mail.init_app(app)


mail = Mail()
