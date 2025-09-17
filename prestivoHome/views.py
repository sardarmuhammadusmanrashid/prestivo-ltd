from django.shortcuts import render
from django.core.mail import send_mail, BadHeaderError
from django.conf import settings
# Create your views here.
from django.contrib import messages
from django.shortcuts import render, redirect

def home_page(request):
    """
    Render the home page of the Prestivo application.
    
    Args:
        request: The HTTP request object.
        
    Returns:
        HttpResponse: Rendered home page template.
    """
    return render(request, "home_page.html")
def about_us(request):
    """Render the about us page of the Prestivo application.
    Args:
        request: The HTTP request object.
    Returns:
        HttpResponse: Rendered about us page template.
    """
    return render(request, "about.html")
def shop(request):
    """Render the shop page of the Prestivo application.
    
    Args:
        request: The HTTP request object.
        
    Returns:
        HttpResponse: Rendered shop page template.
    """
    return render(request, "shop.html")
def contact_us(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        message = request.POST['message']
        subject = f'New Contact Form Message from {name}'

        formatted_message = message.replace('\n', '<br>')

        html_message = f"""
        <html>
        <body>
            <h2>New Contact Form Submission</h2>
            <p><strong>Name:</strong> {name}</p>
            <p><strong>Email:</strong> {email}</p>
            <p><strong>Message:</strong></p>
            <div style="border-left: 3px solid #138496; padding-left: 15px; margin: 10px 0;">
                {formatted_message}
            </div>
            <hr>
            <p><small>This message was sent from the Prestivo Ltd contact form.</small></p>
        </body>
        </html>
        """

        plain_message = f"""
        New Contact Form Submission

        Name: {name}
        Email: {email}

        Message:
        {message}

        ---
        This message was sent from the Prestivo Ltd contact form.
        """

        try:
            # Send email to company
            try:
                send_mail(
                    subject=subject,
                    message=plain_message,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[settings.DEFAULT_FROM_EMAIL],
                    html_message=html_message,
                    fail_silently=False,
                )
            except Exception as e:
                print(f"Error sending email: {e}")
                
            # Send confirmation email to user (optional)
            confirmation_subject = 'Thank you for contacting Prestivo Ltd'
            confirmation_message = f"""
            Dear {name},

            Thank you for contacting us. We have received your message and will get back to you within 24 hours.

            Your message:
            {message}

            Best regards,
            Prestivo Ltd Team
            """

            send_mail(subject=confirmation_subject,
                      message=confirmation_message,
                      from_email=settings.DEFAULT_FROM_EMAIL,
                      recipient_list=[email],
                      fail_silently=True,  
                      )

            messages.success(request, 'Thank you for your message! We will get back to you soon.')
            return redirect('contact-us')

        except Exception as e:
            messages.error(request, 'Sorry, there was an error sending your message. Please try again later.')

    return render(request, "contact.html")
