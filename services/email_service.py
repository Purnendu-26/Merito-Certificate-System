"""
Email service for sending certificates to students.
"""

import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
from pathlib import Path
from typing import List, Dict


def send_certificate_email(
    recipient_email: str,
    recipient_name: str,
    certificate_path: Path,
    smtp_config: Dict[str, any]
) -> Dict[str, any]:
    """
    Send certificate via email to a single recipient.
    
    Args:
        recipient_email: Email address of the recipient
        recipient_name: Name of the recipient
        certificate_path: Path to the certificate file
        smtp_config: SMTP configuration dictionary
        
    Returns:
        Dictionary with success status and message
    """
    try:
        # Create message
        msg = MIMEMultipart()
        msg['From'] = smtp_config['sender']
        msg['To'] = recipient_email
        msg['Subject'] = f"Your Certificate of Achievement - {recipient_name}"
        
        # Email body
        body = f"""
Dear {recipient_name},

Congratulations! 🎉

We are pleased to present you with your Certificate of Achievement. This certificate recognizes your participation and accomplishments.

Please find your certificate attached to this email.

Best regards,
Merito Certificate Team

---
This is an automated email. Please do not reply to this message.
        """
        
        msg.attach(MIMEText(body, 'plain'))
        
        # Attach certificate
        if certificate_path.exists():
            with open(certificate_path, 'rb') as attachment:
                part = MIMEBase('application', 'octet-stream')
                part.set_payload(attachment.read())
                encoders.encode_base64(part)
                part.add_header(
                    'Content-Disposition',
                    f'attachment; filename= {certificate_path.name}'
                )
                msg.attach(part)
        else:
            return {
                "success": False,
                "error": f"Certificate file not found: {certificate_path}"
            }
        
        # Send email
        server = smtplib.SMTP(smtp_config['server'], smtp_config['port'])
        server.starttls()
        server.login(smtp_config['username'], smtp_config['password'])
        server.send_message(msg)
        server.quit()
        
        return {
            "success": True,
            "message": f"Certificate sent to {recipient_email}"
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }


def send_certificates_bulk(
    certificates: List[Dict[str, any]],
    smtp_config: Dict[str, any]
) -> Dict[str, any]:
    """
    Send certificates to multiple recipients.
    
    Args:
        certificates: List of dicts with 'email', 'name', and 'certificate_path'
        smtp_config: SMTP configuration dictionary
        
    Returns:
        Dictionary with success count, failed count, and details
    """
    results = {
        "success_count": 0,
        "failed_count": 0,
        "details": []
    }
    
    for cert in certificates:
        result = send_certificate_email(
            recipient_email=cert['email'],
            recipient_name=cert['name'],
            certificate_path=cert['certificate_path'],
            smtp_config=smtp_config
        )
        
        if result['success']:
            results['success_count'] += 1
        else:
            results['failed_count'] += 1
        
        results['details'].append({
            'email': cert['email'],
            'name': cert['name'],
            'success': result['success'],
            'message': result.get('message') or result.get('error')
        })
    
    return results


def send_certificate_email_html(
    recipient_email: str,
    recipient_name: str,
    certificate_path: Path,
    event_name: str,
    smtp_config: Dict[str, any]
) -> Dict[str, any]:
    """
    Send certificate via email with HTML formatting.
    
    Args:
        recipient_email: Email address of the recipient
        recipient_name: Name of the recipient
        certificate_path: Path to the certificate file
        event_name: Name of the event
        smtp_config: SMTP configuration dictionary
        
    Returns:
        Dictionary with success status and message
    """
    try:
        # Create message
        msg = MIMEMultipart('alternative')
        msg['From'] = smtp_config['sender']
        msg['To'] = recipient_email
        msg['Subject'] = f"🎓 Your Certificate - {event_name}"
        
        # HTML email body
        html_body = f"""
<!DOCTYPE html>
<html>
<head>
    <style>
        body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
        .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
        .header {{ background: linear-gradient(135deg, #512888 0%, #7c3aed 100%); color: white; padding: 30px; text-align: center; border-radius: 10px 10px 0 0; }}
        .content {{ background: #f8f9fa; padding: 30px; border-radius: 0 0 10px 10px; }}
        .certificate-icon {{ font-size: 48px; margin-bottom: 10px; }}
        .button {{ background: linear-gradient(135deg, #512888 0%, #7c3aed 100%); color: white; padding: 12px 30px; text-decoration: none; border-radius: 5px; display: inline-block; margin-top: 20px; }}
        .footer {{ text-align: center; margin-top: 30px; color: #666; font-size: 12px; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <div class="certificate-icon">🎓</div>
            <h1>Congratulations, {recipient_name}!</h1>
        </div>
        <div class="content">
            <p>We are thrilled to present you with your <strong>Certificate of Achievement</strong> for <strong>{event_name}</strong>.</p>
            
            <p>This certificate recognizes your dedication, participation, and accomplishments. We hope this achievement serves as a milestone in your journey.</p>
            
            <p><strong>Your certificate is attached to this email.</strong></p>
            
            <p>Keep up the excellent work!</p>
            
            <p style="margin-top: 30px;">
                <em>Best regards,</em><br>
                <strong>Merito Certificate Team</strong>
            </p>
        </div>
        <div class="footer">
            <p>This is an automated email from Merito Certificate Management System.</p>
            <p>© 2025 Merito. All rights reserved.</p>
        </div>
    </div>
</body>
</html>
        """
        
        # Attach HTML body
        msg.attach(MIMEText(html_body, 'html'))
        
        # Attach certificate
        if certificate_path.exists():
            with open(certificate_path, 'rb') as attachment:
                part = MIMEBase('application', 'octet-stream')
                part.set_payload(attachment.read())
                encoders.encode_base64(part)
                part.add_header(
                    'Content-Disposition',
                    f'attachment; filename= {certificate_path.name}'
                )
                msg.attach(part)
        else:
            return {
                "success": False,
                "error": f"Certificate file not found: {certificate_path}"
            }
        
        # Send email
        server = smtplib.SMTP(smtp_config['server'], smtp_config['port'])
        server.starttls()
        server.login(smtp_config['username'], smtp_config['password'])
        server.send_message(msg)
        server.quit()
        
        return {
            "success": True,
            "message": f"Certificate sent to {recipient_email}"
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
