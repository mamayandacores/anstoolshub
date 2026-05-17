from flask import Flask, render_template, request, jsonify, send_file, Response
from PIL import Image
import io
import base64
import urllib.parse
import math
import random
import string
import qrcode
import requests
import json
import os
import colorsys
from fpdf import FPDF
from datetime import datetime, date
from collections import Counter
import PyPDF2

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

TOOLS = [
    {"name": "Image Compressor", "slug": "image-compressor", "category": "images"},
    {"name": "Image Resizer", "slug": "image-resizer", "category": "images"},
    {"name": "Image to PDF", "slug": "image-to-pdf", "category": "images"},
    {"name": "JPG to PNG", "slug": "jpg-to-png", "category": "images"},
    {"name": "PNG to JPG", "slug": "png-to-jpg", "category": "images"},
    {"name": "PDF Merger", "slug": "pdf-merger", "category": "pdf"},
    {"name": "Word Counter", "slug": "word-counter", "category": "text"},
    {"name": "Case Converter", "slug": "case-converter", "category": "text"},
    {"name": "Base64 Encoder/Decoder", "slug": "base64", "category": "text"},
    {"name": "URL Encoder/Decoder", "slug": "url-encoder", "category": "text"},
    {"name": "Age Calculator", "slug": "age-calculator", "category": "calculators"},
    {"name": "BMI Calculator", "slug": "bmi-calculator", "category": "calculators"},
    {"name": "Percentage Calculator", "slug": "percentage-calculator", "category": "calculators"},
    {"name": "Unit Converter", "slug": "unit-converter", "category": "converters"},
    {"name": "Random Number Generator", "slug": "random-number", "category": "calculators"},
    {"name": "Text to Speech", "slug": "text-to-speech", "category": "text"},
    {"name": "QR Code Generator", "slug": "qr-generator", "category": "text"},
    {"name": "EMI Calculator", "slug": "emi-calculator", "category": "calculators"},
    {"name": "Tip Calculator", "slug": "tip-calculator", "category": "calculators"},
    {"name": "Invoice Generator", "slug": "invoice-generator", "category": "pdf"},
    {"name": "Password Generator", "slug": "password-generator", "category": "text"},
    {"name": "Color Picker", "slug": "color-picker", "category": "converters"},
    {"name": "Meta Tag Generator", "slug": "meta-tag-generator", "category": "text"},
    {"name": "TikTok Downloader", "slug": "tiktok-downloader", "category": "downloaders"},
    {"name": "Instagram Downloader", "slug": "instagram-downloader", "category": "downloaders"},
]

@app.route('/')
def index():
    return render_template('index.html',
        title="ANS Tools - Free Online Tools for Everyone",
        description="25+ free online tools for images, PDF, text, calculators, converters and more. No signup required. Works on any device.",
        keywords="free online tools, image compressor, pdf merger, word counter, calculator, converter",
        canonical="https://anstools.xyz",
        tools=TOOLS
    )

@app.route('/about')
def about():
    return render_template('about.html',
        title="About - ANS Tools",
        description="ANS Tools provides 25+ free online tools for images, PDF, text processing, calculators, and more. Learn about our mission.",
        keywords="about ans tools, free online tools",
        canonical="https://anstools.xyz/about"
    )

@app.route('/contact')
def contact():
    return render_template('contact.html',
        title="Contact - ANS Tools",
        description="Get in touch with the ANS Tools team. We're here to help with any questions or feedback.",
        keywords="contact ans tools",
        canonical="https://anstools.xyz/contact"
    )

@app.route('/privacy-policy')
def privacy():
    return render_template('privacy.html',
        title="Privacy Policy - ANS Tools",
        description="Read the ANS Tools privacy policy. Learn how we handle your data and protect your privacy.",
        keywords="privacy policy ans tools",
        canonical="https://anstools.xyz/privacy-policy"
    )

@app.route('/terms')
def terms():
    return render_template('terms.html',
        title="Terms of Service - ANS Tools",
        description="Read the ANS Tools terms of service and usage policies.",
        keywords="terms of service ans tools",
        canonical="https://anstools.xyz/terms"
    )

@app.route('/disclaimer')
def disclaimer():
    return render_template('disclaimer.html',
        title="Disclaimer - ANS Tools",
        description="Read the ANS Tools disclaimer. All tools are provided as-is for informational purposes.",
        keywords="disclaimer ans tools",
        canonical="https://anstools.xyz/disclaimer"
    )

@app.route('/tools/image-compressor', methods=['GET', 'POST'])
def image_compressor():
    result = None
    if request.method == 'POST':
        if 'image' not in request.files:
            result = {'error': 'No file uploaded'}
        else:
            f = request.files['image']
            quality = int(request.form.get('quality', 80))
            img = Image.open(f)
            original_size = f.tell() if hasattr(f, 'tell') else 0
            img_io = io.BytesIO()
            fmt = img.format if img.format else 'JPEG'
            if fmt == 'PNG' and quality < 100:
                img.save(img_io, format='PNG', optimize=True)
            else:
                if img.mode in ('RGBA', 'P'):
                    img = img.convert('RGB')
                img.save(img_io, format='JPEG', quality=quality, optimize=True)
                fmt = 'JPEG'
            img_io.seek(0)
            data = img_io.getvalue()
            b64 = base64.b64encode(data).decode()
            ext = 'jpg' if fmt == 'JPEG' else 'png'
            result = {
                'b64': b64,
                'ext': ext,
                'new_size': len(data),
                'mime': 'image/jpeg' if fmt == 'JPEG' else 'image/png'
            }
    return render_template('tools/image_compressor.html',
        title="Image Compressor - Free Online | ANS Tools",
        description="Compress images online for free. Reduce image file size without losing quality. Supports JPG, PNG. No signup required.",
        keywords="image compressor, compress image online, reduce image size",
        canonical="https://anstools.xyz/tools/image-compressor",
        result=result
    )

@app.route('/tools/image-resizer', methods=['GET', 'POST'])
def image_resizer():
    result = None
    if request.method == 'POST':
        if 'image' not in request.files:
            result = {'error': 'No file uploaded'}
        else:
            f = request.files['image']
            width = int(request.form.get('width', 800))
            height = int(request.form.get('height', 600))
            maintain_ratio = request.form.get('maintain_ratio') == 'on'
            img = Image.open(f)
            if maintain_ratio:
                img.thumbnail((width, height), Image.LANCZOS)
            else:
                img = img.resize((width, height), Image.LANCZOS)
            img_io = io.BytesIO()
            fmt = 'JPEG'
            if img.mode in ('RGBA', 'P'):
                img = img.convert('RGB')
            img.save(img_io, format=fmt, quality=90)
            img_io.seek(0)
            data = img_io.getvalue()
            b64 = base64.b64encode(data).decode()
            result = {'b64': b64, 'width': img.width, 'height': img.height, 'new_size': len(data)}
    return render_template('tools/image_resizer.html',
        title="Image Resizer - Free Online | ANS Tools",
        description="Resize images online for free. Change image dimensions in pixels. Maintain aspect ratio option. JPG, PNG supported.",
        keywords="image resizer, resize image online, change image size",
        canonical="https://anstools.xyz/tools/image-resizer",
        result=result
    )

@app.route('/tools/image-to-pdf', methods=['GET', 'POST'])
def image_to_pdf():
    result = None
    if request.method == 'POST':
        files = request.files.getlist('images')
        if not files or not files[0].filename:
            result = {'error': 'No files uploaded'}
        else:
            pdf = FPDF()
            for f in files:
                img = Image.open(f)
                if img.mode in ('RGBA', 'P'):
                    img = img.convert('RGB')
                img_io = io.BytesIO()
                img.save(img_io, format='JPEG', quality=90)
                img_io.seek(0)
                pdf.add_page()
                w, h = img.size
                page_w, page_h = 210, 297
                ratio = min(page_w / w, page_h / h)
                new_w = w * ratio * 3.7795
                new_h = h * ratio * 3.7795
                x = (page_w - new_w / 3.7795) / 2
                y = (page_h - new_h / 3.7795) / 2
                import tempfile
                with tempfile.NamedTemporaryFile(suffix='.jpg', delete=False) as tmp:
                    tmp.write(img_io.getvalue())
                    tmp_path = tmp.name
                pdf.image(tmp_path, x=x, y=y, w=new_w / 3.7795, h=new_h / 3.7795)
                os.unlink(tmp_path)
            pdf_bytes = pdf.output()
            b64 = base64.b64encode(bytes(pdf_bytes)).decode()
            result = {'b64': b64, 'count': len(files)}
    return render_template('tools/image_to_pdf.html',
        title="Image to PDF - Free Online | ANS Tools",
        description="Convert images to PDF online for free. Multiple images to one PDF. JPG, PNG supported. No signup needed.",
        keywords="image to pdf, convert image to pdf online",
        canonical="https://anstools.xyz/tools/image-to-pdf",
        result=result
    )

@app.route('/tools/jpg-to-png', methods=['GET', 'POST'])
def jpg_to_png():
    result = None
    if request.method == 'POST':
        if 'image' not in request.files:
            result = {'error': 'No file uploaded'}
        else:
            f = request.files['image']
            img = Image.open(f)
            img_io = io.BytesIO()
            img.save(img_io, format='PNG')
            img_io.seek(0)
            data = img_io.getvalue()
            b64 = base64.b64encode(data).decode()
            result = {'b64': b64, 'new_size': len(data)}
    return render_template('tools/jpg_to_png.html',
        title="JPG to PNG Converter - Free Online | ANS Tools",
        description="Convert JPG to PNG online for free. High quality JPG to PNG conversion. No signup, no watermark.",
        keywords="jpg to png, convert jpg to png online, jpeg to png",
        canonical="https://anstools.xyz/tools/jpg-to-png",
        result=result
    )

@app.route('/tools/png-to-jpg', methods=['GET', 'POST'])
def png_to_jpg():
    result = None
    if request.method == 'POST':
        if 'image' not in request.files:
            result = {'error': 'No file uploaded'}
        else:
            f = request.files['image']
            quality = int(request.form.get('quality', 90))
            img = Image.open(f)
            if img.mode in ('RGBA', 'P', 'LA'):
                bg = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'P':
                    img = img.convert('RGBA')
                bg.paste(img, mask=img.split()[3] if img.mode == 'RGBA' else None)
                img = bg
            elif img.mode != 'RGB':
                img = img.convert('RGB')
            img_io = io.BytesIO()
            img.save(img_io, format='JPEG', quality=quality)
            img_io.seek(0)
            data = img_io.getvalue()
            b64 = base64.b64encode(data).decode()
            result = {'b64': b64, 'new_size': len(data)}
    return render_template('tools/png_to_jpg.html',
        title="PNG to JPG Converter - Free Online | ANS Tools",
        description="Convert PNG to JPG online for free. Transparent PNG to white background JPG. Adjustable quality. No signup.",
        keywords="png to jpg, convert png to jpg online, png to jpeg",
        canonical="https://anstools.xyz/tools/png-to-jpg",
        result=result
    )

@app.route('/tools/pdf-merger', methods=['GET', 'POST'])
def pdf_merger():
    result = None
    if request.method == 'POST':
        files = request.files.getlist('pdfs')
        if not files or not files[0].filename:
            result = {'error': 'No files uploaded'}
        else:
            try:
                writer = PyPDF2.PdfWriter()
                for f in files:
                    reader = PyPDF2.PdfReader(f)
                    for page in reader.pages:
                        writer.add_page(page)
                pdf_io = io.BytesIO()
                writer.write(pdf_io)
                pdf_io.seek(0)
                data = pdf_io.getvalue()
                b64 = base64.b64encode(data).decode()
                result = {'b64': b64, 'count': len(files)}
            except Exception as e:
                result = {'error': str(e)}
    return render_template('tools/pdf_merger.html',
        title="PDF Merger - Free Online | ANS Tools",
        description="Merge multiple PDF files into one online for free. Easy PDF combiner. No signup, no watermark.",
        keywords="pdf merger, merge pdf online, combine pdf files",
        canonical="https://anstools.xyz/tools/pdf-merger",
        result=result
    )

@app.route('/tools/word-counter', methods=['GET', 'POST'])
def word_counter():
    result = None
    if request.method == 'POST':
        text = request.form.get('text', '')
        if text.strip():
            words = text.split()
            word_count = len(words)
            char_count = len(text)
            char_no_spaces = len(text.replace(' ', ''))
            sentences = text.count('.') + text.count('!') + text.count('?')
            paragraphs = len([p for p in text.split('\n\n') if p.strip()])
            reading_time = round(word_count / 238, 1)
            speaking_time = round(word_count / 150, 1)
            clean_words = [w.strip('.,!?;:\'"()[]{}').lower() for w in words if len(w.strip('.,!?;:\'"()[]{}')) > 2]
            top_keywords = Counter(clean_words).most_common(5)
            result = {
                'words': word_count,
                'characters': char_count,
                'characters_no_spaces': char_no_spaces,
                'sentences': sentences,
                'paragraphs': paragraphs,
                'reading_time': reading_time,
                'speaking_time': speaking_time,
                'top_keywords': top_keywords,
                'text': text
            }
        else:
            result = {'error': 'Please enter some text'}
    return render_template('tools/word_counter.html',
        title="Word Counter - Free Online | ANS Tools",
        description="Count words, characters, sentences, and paragraphs online for free. Get reading time and top keywords instantly.",
        keywords="word counter, character counter, count words online",
        canonical="https://anstools.xyz/tools/word-counter",
        result=result
    )

@app.route('/tools/case-converter', methods=['GET', 'POST'])
def case_converter():
    result = None
    if request.method == 'POST':
        text = request.form.get('text', '')
        conversion = request.form.get('conversion', 'upper')
        if text:
            if conversion == 'upper':
                converted = text.upper()
            elif conversion == 'lower':
                converted = text.lower()
            elif conversion == 'title':
                converted = text.title()
            elif conversion == 'sentence':
                converted = '. '.join(s.strip().capitalize() for s in text.split('.'))
            elif conversion == 'alternate':
                converted = ''.join(c.upper() if i % 2 == 0 else c.lower() for i, c in enumerate(text))
            elif conversion == 'inverse':
                converted = text.swapcase()
            else:
                converted = text
            result = {'converted': converted, 'text': text, 'conversion': conversion}
        else:
            result = {'error': 'Please enter some text'}
    return render_template('tools/case_converter.html',
        title="Case Converter - Free Online | ANS Tools",
        description="Convert text case online for free. UPPERCASE, lowercase, Title Case, Sentence case, Alternate case instantly.",
        keywords="case converter, text case converter, uppercase lowercase converter",
        canonical="https://anstools.xyz/tools/case-converter",
        result=result
    )

@app.route('/tools/base64', methods=['GET', 'POST'])
def base64_tool():
    result = None
    if request.method == 'POST':
        text = request.form.get('text', '')
        action = request.form.get('action', 'encode')
        if text:
            try:
                if action == 'encode':
                    encoded = base64.b64encode(text.encode('utf-8')).decode('utf-8')
                    result = {'output': encoded, 'action': 'encoded'}
                else:
                    decoded = base64.b64decode(text).decode('utf-8')
                    result = {'output': decoded, 'action': 'decoded'}
            except Exception as e:
                result = {'error': f'Invalid input: {str(e)}'}
        else:
            result = {'error': 'Please enter some text'}
    return render_template('tools/base64_tool.html',
        title="Base64 Encoder/Decoder - Free Online | ANS Tools",
        description="Encode and decode Base64 online for free. Instant Base64 encoding and decoding tool. No signup required.",
        keywords="base64 encoder decoder, base64 encode online, base64 decode online",
        canonical="https://anstools.xyz/tools/base64",
        result=result
    )

@app.route('/tools/url-encoder', methods=['GET', 'POST'])
def url_encoder():
    result = None
    if request.method == 'POST':
        text = request.form.get('text', '')
        action = request.form.get('action', 'encode')
        if text:
            if action == 'encode':
                output = urllib.parse.quote(text)
                result = {'output': output, 'action': 'encoded'}
            else:
                output = urllib.parse.unquote(text)
                result = {'output': output, 'action': 'decoded'}
        else:
            result = {'error': 'Please enter some text'}
    return render_template('tools/url_encoder.html',
        title="URL Encoder/Decoder - Free Online | ANS Tools",
        description="Encode and decode URLs online for free. Percent-encode special characters in URLs instantly.",
        keywords="url encoder decoder, url encode online, percent encoding",
        canonical="https://anstools.xyz/tools/url-encoder",
        result=result
    )

@app.route('/tools/age-calculator', methods=['GET', 'POST'])
def age_calculator():
    result = None
    if request.method == 'POST':
        dob_str = request.form.get('dob', '')
        if dob_str:
            try:
                dob = date.fromisoformat(dob_str)
                today = date.today()
                if dob > today:
                    result = {'error': 'Date of birth cannot be in the future'}
                else:
                    years = today.year - dob.year
                    months = today.month - dob.month
                    days = today.day - dob.day
                    if days < 0:
                        months -= 1
                        prev_month = today.replace(day=1) - __import__('datetime').timedelta(days=1)
                        days += prev_month.day
                    if months < 0:
                        years -= 1
                        months += 12
                    total_days = (today - dob).days
                    total_months = years * 12 + months
                    next_bday_year = today.year if (today.month, today.day) <= (dob.month, dob.day) else today.year + 1
                    try:
                        next_bday = date(next_bday_year, dob.month, dob.day)
                    except ValueError:
                        next_bday = date(next_bday_year, dob.month, 28)
                    days_to_bday = (next_bday - today).days
                    result = {
                        'years': years, 'months': months, 'days': days,
                        'total_days': total_days, 'total_months': total_months,
                        'total_weeks': total_days // 7,
                        'total_hours': total_days * 24,
                        'day_of_week': dob.strftime('%A'),
                        'dob_formatted': dob.strftime('%B %d, %Y'),
                        'days_to_bday': days_to_bday,
                        'next_bday': next_bday.strftime('%B %d, %Y')
                    }
            except ValueError:
                result = {'error': 'Invalid date format'}
        else:
            result = {'error': 'Please enter a date of birth'}
    return render_template('tools/age_calculator.html',
        title="Age Calculator - Free Online | ANS Tools",
        description="Calculate exact age in years, months, and days online for free. Find days to next birthday and more.",
        keywords="age calculator, calculate age online, birthday calculator",
        canonical="https://anstools.xyz/tools/age-calculator",
        result=result
    )

@app.route('/tools/bmi-calculator', methods=['GET', 'POST'])
def bmi_calculator():
    result = None
    if request.method == 'POST':
        unit = request.form.get('unit', 'metric')
        try:
            if unit == 'metric':
                weight = float(request.form.get('weight', 0))
                height = float(request.form.get('height', 0)) / 100
            else:
                weight_lb = float(request.form.get('weight', 0))
                height_ft = float(request.form.get('height_ft', 0))
                height_in = float(request.form.get('height_in', 0))
                weight = weight_lb * 0.453592
                height = (height_ft * 12 + height_in) * 0.0254
            if height <= 0 or weight <= 0:
                result = {'error': 'Please enter valid height and weight'}
            else:
                bmi = round(weight / (height ** 2), 1)
                if bmi < 18.5:
                    category = 'Underweight'
                    color = '#F59E0B'
                    percent = max(5, bmi / 18.5 * 25)
                elif bmi < 25:
                    category = 'Normal weight'
                    color = '#10B981'
                    percent = 25 + (bmi - 18.5) / 6.5 * 25
                elif bmi < 30:
                    category = 'Overweight'
                    color = '#F59E0B'
                    percent = 50 + (bmi - 25) / 5 * 25
                else:
                    category = 'Obese'
                    color = '#EF4444'
                    percent = min(95, 75 + (bmi - 30) / 10 * 25)
                result = {'bmi': bmi, 'category': category, 'color': color, 'percent': round(percent, 1)}
        except (ValueError, ZeroDivisionError):
            result = {'error': 'Please enter valid numbers'}
    return render_template('tools/bmi_calculator.html',
        title="BMI Calculator - Free Online | ANS Tools",
        description="Calculate your Body Mass Index (BMI) online for free. Metric and imperial units. Get your BMI category instantly.",
        keywords="bmi calculator, body mass index, bmi calculator online",
        canonical="https://anstools.xyz/tools/bmi-calculator",
        result=result
    )

@app.route('/tools/percentage-calculator', methods=['GET', 'POST'])
def percentage_calculator():
    result = None
    if request.method == 'POST':
        mode = request.form.get('mode', '1')
        try:
            if mode == '1':
                x = float(request.form.get('x', 0))
                y = float(request.form.get('y', 0))
                res = round((x / 100) * y, 2)
                result = {'answer': res, 'mode': 1, 'x': x, 'y': y,
                          'label': f"{x}% of {y} = {res}"}
            elif mode == '2':
                x = float(request.form.get('x', 0))
                y = float(request.form.get('y', 0))
                if y == 0:
                    result = {'error': 'Cannot divide by zero'}
                else:
                    res = round((x / y) * 100, 2)
                    result = {'answer': res, 'mode': 2, 'x': x, 'y': y,
                              'label': f"{x} is {res}% of {y}"}
            elif mode == '3':
                x = float(request.form.get('x', 0))
                y = float(request.form.get('y', 0))
                if x == 0:
                    result = {'error': 'Cannot divide by zero'}
                else:
                    res = round(((y - x) / x) * 100, 2)
                    label = 'increase' if res >= 0 else 'decrease'
                    result = {'answer': abs(res), 'mode': 3, 'x': x, 'y': y,
                              'label': f"{abs(res)}% {label} from {x} to {y}"}
        except (ValueError, ZeroDivisionError):
            result = {'error': 'Please enter valid numbers'}
    return render_template('tools/percentage_calculator.html',
        title="Percentage Calculator - Free Online | ANS Tools",
        description="Calculate percentages online for free. Find percentage of a number, percentage change, and more.",
        keywords="percentage calculator, calculate percentage online, percent calculator",
        canonical="https://anstools.xyz/tools/percentage-calculator",
        result=result
    )

@app.route('/tools/unit-converter', methods=['GET', 'POST'])
def unit_converter():
    result = None
    conversions = {
        'length': {'mm': 0.001, 'cm': 0.01, 'm': 1, 'km': 1000, 'inch': 0.0254, 'foot': 0.3048, 'yard': 0.9144, 'mile': 1609.344},
        'weight': {'mg': 0.000001, 'g': 0.001, 'kg': 1, 'ton': 1000, 'oz': 0.028349, 'lb': 0.453592},
        'volume': {'ml': 0.001, 'l': 1, 'gallon': 3.78541, 'quart': 0.946353, 'pint': 0.473176, 'cup': 0.236588, 'fl_oz': 0.029574},
        'speed': {'kmh': 1, 'mph': 1.60934, 'ms': 3.6, 'knot': 1.852},
    }
    if request.method == 'POST':
        category = request.form.get('category', 'length')
        from_unit = request.form.get('from_unit', 'm')
        to_unit = request.form.get('to_unit', 'km')
        try:
            value = float(request.form.get('value', 0))
            if category == 'temperature':
                from_t = request.form.get('from_unit', 'celsius')
                to_t = request.form.get('to_unit', 'fahrenheit')
                if from_t == 'celsius':
                    celsius = value
                elif from_t == 'fahrenheit':
                    celsius = (value - 32) * 5 / 9
                else:
                    celsius = value - 273.15
                if to_t == 'celsius':
                    converted = celsius
                elif to_t == 'fahrenheit':
                    converted = celsius * 9 / 5 + 32
                else:
                    converted = celsius + 273.15
                converted = round(converted, 4)
                result = {'value': value, 'converted': converted, 'from_unit': from_t, 'to_unit': to_t, 'category': category}
            elif category in conversions:
                units = conversions[category]
                if from_unit in units and to_unit in units:
                    in_base = value * units[from_unit]
                    converted = round(in_base / units[to_unit], 6)
                    result = {'value': value, 'converted': converted, 'from_unit': from_unit, 'to_unit': to_unit, 'category': category}
                else:
                    result = {'error': 'Invalid units selected'}
            else:
                result = {'error': 'Invalid category'}
        except ValueError:
            result = {'error': 'Please enter a valid number'}
    return render_template('tools/unit_converter.html',
        title="Unit Converter - Free Online | ANS Tools",
        description="Convert units online for free. Length, weight, temperature, volume, speed conversions. Fast and accurate.",
        keywords="unit converter, length converter, weight converter, temperature converter",
        canonical="https://anstools.xyz/tools/unit-converter",
        result=result,
        conversions=conversions
    )

@app.route('/tools/random-number', methods=['GET', 'POST'])
def random_number():
    result = None
    if request.method == 'POST':
        try:
            min_val = int(request.form.get('min', 1))
            max_val = int(request.form.get('max', 100))
            count = min(int(request.form.get('count', 1)), 100)
            if min_val > max_val:
                result = {'error': 'Min value must be less than max value'}
            else:
                numbers = [random.randint(min_val, max_val) for _ in range(count)]
                result = {'numbers': numbers, 'min': min_val, 'max': max_val, 'count': count}
        except ValueError:
            result = {'error': 'Please enter valid numbers'}
    return render_template('tools/random_number.html',
        title="Random Number Generator - Free Online | ANS Tools",
        description="Generate random numbers online for free. Set min, max range and quantity. Instant random number generation.",
        keywords="random number generator, generate random numbers online",
        canonical="https://anstools.xyz/tools/random-number",
        result=result
    )

@app.route('/tools/text-to-speech')
def text_to_speech():
    return render_template('tools/text_to_speech.html',
        title="Text to Speech - Free Online | ANS Tools",
        description="Convert text to speech online for free. Use your browser's built-in text-to-speech. Multiple voices and speeds.",
        keywords="text to speech, tts online, convert text to audio",
        canonical="https://anstools.xyz/tools/text-to-speech"
    )

@app.route('/tools/qr-generator', methods=['GET', 'POST'])
def qr_generator():
    result = None
    if request.method == 'POST':
        text = request.form.get('text', '')
        size = int(request.form.get('size', 10))
        if text:
            qr = qrcode.QRCode(version=1, box_size=size, border=4)
            qr.add_data(text)
            qr.make(fit=True)
            img = qr.make_image(fill_color='black', back_color='white')
            img_io = io.BytesIO()
            img.save(img_io, format='PNG')
            img_io.seek(0)
            b64 = base64.b64encode(img_io.getvalue()).decode()
            result = {'b64': b64, 'text': text}
        else:
            result = {'error': 'Please enter text or URL to generate QR code'}
    return render_template('tools/qr_generator.html',
        title="QR Code Generator - Free Online | ANS Tools",
        description="Generate QR codes online for free. Create QR codes for URLs, text, contact info. Download as PNG instantly.",
        keywords="qr code generator, create qr code online, free qr code maker",
        canonical="https://anstools.xyz/tools/qr-generator",
        result=result
    )

@app.route('/tools/emi-calculator', methods=['GET', 'POST'])
def emi_calculator():
    result = None
    if request.method == 'POST':
        try:
            principal = float(request.form.get('principal', 0))
            annual_rate = float(request.form.get('rate', 0))
            tenure_months = int(request.form.get('tenure', 0))
            if principal <= 0 or annual_rate <= 0 or tenure_months <= 0:
                result = {'error': 'Please enter valid positive values'}
            else:
                r = annual_rate / 12 / 100
                emi = principal * r * (1 + r) ** tenure_months / ((1 + r) ** tenure_months - 1)
                total_payment = emi * tenure_months
                total_interest = total_payment - principal
                schedule = []
                balance = principal
                for month in range(1, min(tenure_months + 1, 13)):
                    interest_paid = balance * r
                    principal_paid = emi - interest_paid
                    balance -= principal_paid
                    schedule.append({
                        'month': month,
                        'emi': round(emi, 2),
                        'principal': round(principal_paid, 2),
                        'interest': round(interest_paid, 2),
                        'balance': round(max(balance, 0), 2)
                    })
                result = {
                    'emi': round(emi, 2),
                    'total_payment': round(total_payment, 2),
                    'total_interest': round(total_interest, 2),
                    'principal': principal,
                    'schedule': schedule
                }
        except (ValueError, ZeroDivisionError):
            result = {'error': 'Please enter valid numbers'}
    return render_template('tools/emi_calculator.html',
        title="EMI Calculator - Free Online | ANS Tools",
        description="Calculate loan EMI online for free. Get monthly installment, total interest, and amortization schedule instantly.",
        keywords="emi calculator, loan emi calculator, monthly installment calculator",
        canonical="https://anstools.xyz/tools/emi-calculator",
        result=result
    )

@app.route('/tools/tip-calculator', methods=['GET', 'POST'])
def tip_calculator():
    result = None
    if request.method == 'POST':
        try:
            bill = float(request.form.get('bill', 0))
            tip_percent = float(request.form.get('tip_percent', 15))
            people = int(request.form.get('people', 1))
            if bill <= 0:
                result = {'error': 'Please enter a valid bill amount'}
            elif people <= 0:
                result = {'error': 'Number of people must be at least 1'}
            else:
                tip_amount = bill * (tip_percent / 100)
                total_bill = bill + tip_amount
                tip_per_person = tip_amount / people
                total_per_person = total_bill / people
                result = {
                    'bill': round(bill, 2),
                    'tip_percent': tip_percent,
                    'tip_amount': round(tip_amount, 2),
                    'total_bill': round(total_bill, 2),
                    'tip_per_person': round(tip_per_person, 2),
                    'total_per_person': round(total_per_person, 2),
                    'people': people
                }
        except ValueError:
            result = {'error': 'Please enter valid numbers'}
    return render_template('tools/tip_calculator.html',
        title="Tip Calculator - Free Online | ANS Tools",
        description="Calculate tip and split bill online for free. Find tip amount per person and total bill with tip instantly.",
        keywords="tip calculator, bill splitter, calculate tip online",
        canonical="https://anstools.xyz/tools/tip-calculator",
        result=result
    )

@app.route('/tools/invoice-generator', methods=['GET', 'POST'])
def invoice_generator():
    result = None
    if request.method == 'POST':
        try:
            biz_name = request.form.get('biz_name', 'Your Business')
            biz_address = request.form.get('biz_address', '')
            biz_email = request.form.get('biz_email', '')
            client_name = request.form.get('client_name', 'Client')
            client_address = request.form.get('client_address', '')
            invoice_no = request.form.get('invoice_no', 'INV-001')
            invoice_date = request.form.get('invoice_date', date.today().isoformat())
            due_date = request.form.get('due_date', '')
            tax_rate = float(request.form.get('tax_rate', 0))
            items_desc = request.form.getlist('item_desc')
            items_qty = request.form.getlist('item_qty')
            items_price = request.form.getlist('item_price')
            items = []
            subtotal = 0
            for i in range(len(items_desc)):
                if items_desc[i].strip():
                    qty = float(items_qty[i]) if i < len(items_qty) else 1
                    price = float(items_price[i]) if i < len(items_price) else 0
                    total_line = qty * price
                    subtotal += total_line
                    items.append({'desc': items_desc[i], 'qty': qty, 'price': price, 'total': total_line})
            tax = subtotal * tax_rate / 100
            grand_total = subtotal + tax
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font('Helvetica', 'B', 20)
            pdf.set_text_color(37, 99, 235)
            pdf.cell(0, 12, biz_name, ln=True)
            pdf.set_font('Helvetica', '', 10)
            pdf.set_text_color(100, 116, 139)
            if biz_address:
                pdf.cell(0, 6, biz_address, ln=True)
            if biz_email:
                pdf.cell(0, 6, biz_email, ln=True)
            pdf.ln(6)
            pdf.set_font('Helvetica', 'B', 16)
            pdf.set_text_color(15, 23, 42)
            pdf.cell(0, 10, 'INVOICE', ln=True)
            pdf.set_font('Helvetica', '', 10)
            pdf.set_text_color(100, 116, 139)
            pdf.cell(0, 6, f'Invoice No: {invoice_no}', ln=True)
            pdf.cell(0, 6, f'Date: {invoice_date}', ln=True)
            if due_date:
                pdf.cell(0, 6, f'Due: {due_date}', ln=True)
            pdf.ln(6)
            pdf.set_font('Helvetica', 'B', 11)
            pdf.set_text_color(15, 23, 42)
            pdf.cell(0, 7, f'Bill To: {client_name}', ln=True)
            pdf.set_font('Helvetica', '', 10)
            pdf.set_text_color(100, 116, 139)
            if client_address:
                pdf.cell(0, 6, client_address, ln=True)
            pdf.ln(8)
            pdf.set_fill_color(37, 99, 235)
            pdf.set_text_color(255, 255, 255)
            pdf.set_font('Helvetica', 'B', 10)
            pdf.cell(90, 8, 'Description', fill=True)
            pdf.cell(25, 8, 'Qty', fill=True, align='C')
            pdf.cell(35, 8, 'Unit Price', fill=True, align='R')
            pdf.cell(40, 8, 'Total', fill=True, align='R', ln=True)
            pdf.set_text_color(15, 23, 42)
            pdf.set_font('Helvetica', '', 10)
            for idx, item in enumerate(items):
                fill = idx % 2 == 0
                if fill:
                    pdf.set_fill_color(248, 250, 252)
                pdf.cell(90, 7, item['desc'], fill=fill)
                pdf.cell(25, 7, str(item['qty']), fill=fill, align='C')
                pdf.cell(35, 7, f"${item['price']:.2f}", fill=fill, align='R')
                pdf.cell(40, 7, f"${item['total']:.2f}", fill=fill, align='R', ln=True)
            pdf.ln(4)
            pdf.set_font('Helvetica', '', 10)
            pdf.cell(150, 7, 'Subtotal:', align='R')
            pdf.cell(40, 7, f'${subtotal:.2f}', align='R', ln=True)
            if tax_rate > 0:
                pdf.cell(150, 7, f'Tax ({tax_rate}%):', align='R')
                pdf.cell(40, 7, f'${tax:.2f}', align='R', ln=True)
            pdf.set_font('Helvetica', 'B', 11)
            pdf.cell(150, 8, 'Total:', align='R')
            pdf.cell(40, 8, f'${grand_total:.2f}', align='R', ln=True)
            pdf_bytes = pdf.output()
            b64 = base64.b64encode(bytes(pdf_bytes)).decode()
            result = {'b64': b64, 'invoice_no': invoice_no, 'total': f'{grand_total:.2f}'}
        except Exception as e:
            result = {'error': str(e)}
    return render_template('tools/invoice_generator.html',
        title="Invoice Generator - Free Online | ANS Tools",
        description="Generate professional PDF invoices online for free. Add items, calculate tax, download instantly. No signup needed.",
        keywords="invoice generator, create invoice online, free invoice maker, pdf invoice",
        canonical="https://anstools.xyz/tools/invoice-generator",
        result=result,
        today=date.today().isoformat()
    )

@app.route('/tools/password-generator', methods=['GET', 'POST'])
def password_generator():
    result = None
    if request.method == 'POST':
        length = min(int(request.form.get('length', 16)), 128)
        use_upper = request.form.get('uppercase') == 'on'
        use_lower = request.form.get('lowercase') == 'on'
        use_numbers = request.form.get('numbers') == 'on'
        use_symbols = request.form.get('symbols') == 'on'
        chars = ''
        if use_upper:
            chars += string.ascii_uppercase
        if use_lower:
            chars += string.ascii_lowercase
        if use_numbers:
            chars += string.digits
        if use_symbols:
            chars += '!@#$%^&*()_+-=[]{}|;:,.<>?'
        if not chars:
            chars = string.ascii_letters + string.digits
        password = ''.join(random.choice(chars) for _ in range(length))
        types = sum([use_upper, use_lower, use_numbers, use_symbols])
        if length >= 16 and types >= 3:
            strength = 'Strong'
            strength_color = '#10B981'
            strength_pct = 90
        elif length >= 10 and types >= 2:
            strength = 'Medium'
            strength_color = '#F59E0B'
            strength_pct = 55
        else:
            strength = 'Weak'
            strength_color = '#EF4444'
            strength_pct = 25
        result = {'password': password, 'strength': strength, 'strength_color': strength_color, 'strength_pct': strength_pct}
    return render_template('tools/password_generator.html',
        title="Password Generator - Free Online | ANS Tools",
        description="Generate strong, secure passwords online for free. Customize length and character types. Copy instantly.",
        keywords="password generator, strong password generator, secure password maker",
        canonical="https://anstools.xyz/tools/password-generator",
        result=result
    )

@app.route('/tools/color-picker', methods=['GET', 'POST'])
def color_picker():
    result = None
    if request.method == 'POST':
        hex_color = request.form.get('hex', '#2563EB').lstrip('#')
        try:
            r = int(hex_color[0:2], 16)
            g = int(hex_color[2:4], 16)
            b = int(hex_color[4:6], 16)
            h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
            hsl_h = round(h * 360)
            hsl_s = round(s * 100)
            hsl_l = round(l * 100)
            h_hsv, s_hsv, v_hsv = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            result = {
                'hex': f'#{hex_color.upper()}',
                'rgb': f'rgb({r}, {g}, {b})',
                'hsl': f'hsl({hsl_h}, {hsl_s}%, {hsl_l}%)',
                'hsv': f'hsv({round(h_hsv * 360)}, {round(s_hsv * 100)}%, {round(v_hsv * 100)}%)',
                'r': r, 'g': g, 'b': b,
                'hex_val': hex_color.upper()
            }
        except Exception:
            result = {'error': 'Invalid hex color'}
    return render_template('tools/color_picker.html',
        title="Color Picker - Free Online | ANS Tools",
        description="Pick colors and convert between HEX, RGB, and HSL online for free. Visual color picker with instant conversion.",
        keywords="color picker, hex to rgb, rgb to hex, color converter",
        canonical="https://anstools.xyz/tools/color-picker",
        result=result
    )

@app.route('/tools/meta-tag-generator', methods=['GET', 'POST'])
def meta_tag_generator():
    result = None
    if request.method == 'POST':
        title = request.form.get('title', '')
        description = request.form.get('description', '')
        keywords = request.form.get('keywords', '')
        author = request.form.get('author', '')
        canonical = request.form.get('canonical', '')
        og_image = request.form.get('og_image', '')
        twitter_handle = request.form.get('twitter_handle', '')
        tags = ['<!-- Primary Meta Tags -->',
                f'<title>{title}</title>',
                f'<meta name="title" content="{title}">',
                f'<meta name="description" content="{description}">']
        if keywords:
            tags.append(f'<meta name="keywords" content="{keywords}">')
        if author:
            tags.append(f'<meta name="author" content="{author}">')
        if canonical:
            tags.append(f'<link rel="canonical" href="{canonical}">')
        tags += ['', '<!-- Open Graph / Facebook -->',
                 '<meta property="og:type" content="website">',
                 f'<meta property="og:title" content="{title}">',
                 f'<meta property="og:description" content="{description}">']
        if canonical:
            tags.append(f'<meta property="og:url" content="{canonical}">')
        if og_image:
            tags.append(f'<meta property="og:image" content="{og_image}">')
        tags += ['', '<!-- Twitter -->',
                 '<meta property="twitter:card" content="summary_large_image">',
                 f'<meta property="twitter:title" content="{title}">',
                 f'<meta property="twitter:description" content="{description}">']
        if twitter_handle:
            tags.append(f'<meta property="twitter:site" content="@{twitter_handle.lstrip("@")}">')
        if og_image:
            tags.append(f'<meta property="twitter:image" content="{og_image}">')
        result = {'tags': '\n'.join(tags)}
    return render_template('tools/meta_tag_generator.html',
        title="Meta Tag Generator - Free Online | ANS Tools",
        description="Generate SEO meta tags for your website online for free. Open Graph, Twitter Card, and standard meta tags.",
        keywords="meta tag generator, seo meta tags, open graph generator",
        canonical="https://anstools.xyz/tools/meta-tag-generator",
        result=result
    )

@app.route('/tools/tiktok-downloader', methods=['GET', 'POST'])
def tiktok_downloader():
    result = None
    if request.method == 'POST':
        video_url = request.form.get('url', '').strip()
        if video_url:
            try:
                api_url = "https://tiktok-video-no-watermark2.p.rapidapi.com/"
                querystring = {"url": video_url, "hd": "1"}
                headers = {
                    "x-rapidapi-key": os.environ.get("RAPIDAPI_KEY", "PASTE_YOUR_RAPIDAPI_KEY_HERE"),
                    "x-rapidapi-host": "tiktok-video-no-watermark2.p.rapidapi.com"
                }
                response = requests.get(api_url, headers=headers, params=querystring, timeout=15)
                data = response.json()
                if data.get('data') and data['data'].get('play'):
                    result = {
                        'video_url': data['data']['play'],
                        'thumbnail': data['data'].get('cover', ''),
                        'title': data['data'].get('title', 'TikTok Video'),
                        'author': data['data'].get('author', {}).get('nickname', '')
                    }
                else:
                    result = {'error': 'Could not fetch video. Please check the URL or add your RapidAPI key.'}
            except Exception as e:
                result = {'error': 'Failed to download. Please verify the URL and API key.'}
        else:
            result = {'error': 'Please enter a TikTok video URL'}
    return render_template('tools/tiktok_downloader.html',
        title="TikTok Downloader - Free Online | ANS Tools",
        description="Download TikTok videos without watermark online for free. Just paste the TikTok video URL and download.",
        keywords="tiktok downloader, download tiktok video, tiktok without watermark",
        canonical="https://anstools.xyz/tools/tiktok-downloader",
        result=result
    )

@app.route('/tools/instagram-downloader', methods=['GET', 'POST'])
def instagram_downloader():
    result = None
    if request.method == 'POST':
        post_url = request.form.get('url', '').strip()
        if post_url:
            try:
                api_url = "https://instagram-downloader-download-instagram-videos-stories.p.rapidapi.com/index"
                querystring = {"url": post_url}
                headers = {
                    "x-rapidapi-key": os.environ.get("RAPIDAPI_KEY", "PASTE_YOUR_RAPIDAPI_KEY_HERE"),
                    "x-rapidapi-host": "instagram-downloader-download-instagram-videos-stories.p.rapidapi.com"
                }
                response = requests.get(api_url, headers=headers, params=querystring, timeout=15)
                data = response.json()
                if isinstance(data, list) and len(data) > 0:
                    result = {'media': data[0].get('url', ''), 'thumbnail': data[0].get('thumbnail', ''), 'type': data[0].get('type', 'video')}
                elif data.get('media'):
                    result = {'media': data['media'], 'thumbnail': data.get('thumbnail', '')}
                else:
                    result = {'error': 'Could not fetch media. Please check the URL or add your RapidAPI key.'}
            except Exception as e:
                result = {'error': 'Failed to download. Please verify the URL and API key.'}
        else:
            result = {'error': 'Please enter an Instagram post URL'}
    return render_template('tools/instagram_downloader.html',
        title="Instagram Downloader - Free Online | ANS Tools",
        description="Download Instagram videos and photos online for free. Paste the Instagram post URL and download instantly.",
        keywords="instagram downloader, download instagram video, instagram photo downloader",
        canonical="https://anstools.xyz/tools/instagram-downloader",
        result=result
    )

@app.route('/sitemap.xml')
def sitemap():
    pages = [
        '', '/about', '/contact', '/privacy-policy', '/terms', '/disclaimer',
        '/tools/image-compressor', '/tools/image-resizer', '/tools/image-to-pdf',
        '/tools/jpg-to-png', '/tools/png-to-jpg', '/tools/pdf-merger',
        '/tools/word-counter', '/tools/case-converter', '/tools/base64',
        '/tools/url-encoder', '/tools/age-calculator', '/tools/bmi-calculator',
        '/tools/percentage-calculator', '/tools/unit-converter', '/tools/random-number',
        '/tools/text-to-speech', '/tools/qr-generator', '/tools/emi-calculator',
        '/tools/tip-calculator', '/tools/invoice-generator', '/tools/password-generator',
        '/tools/color-picker', '/tools/meta-tag-generator', '/tools/tiktok-downloader',
        '/tools/instagram-downloader'
    ]
    base = 'https://anstools.xyz'
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n'
    xml += '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for page in pages:
        xml += f'  <url>\n    <loc>{base}{page}</loc>\n    <changefreq>weekly</changefreq>\n    <priority>{"1.0" if page == "" else "0.8"}</priority>\n  </url>\n'
    xml += '</urlset>'
    return Response(xml, mimetype='application/xml')

@app.route('/robots.txt')
def robots():
    return Response("User-agent: *\nAllow: /\nSitemap: https://anstools.xyz/sitemap.xml\n", mimetype='text/plain')

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
