from django.shortcuts import render, redirect
from .models import ContactInquiry, Product  # เพิ่ม Product เข้ามาที่นี่
from django.contrib import messages

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

# ฟังก์ชันสำหรับหน้า Contact: รองรับทั้งการเปิดหน้าเว็บ (GET) และการส่งฟอร์ม (POST)
def contact(request):
    if request.method == "POST":
        f_name = request.POST.get('first_name')
        l_name = request.POST.get('last_name')
        l_id = request.POST.get('line_id')
        phone = request.POST.get('mobile_phone')
        msg = request.POST.get('message')

        # บันทึกข้อมูลลงฐานข้อมูล webuok_db ในตาราง contact_inquiries
        new_contact = ContactInquiry(
            first_name=f_name,
            last_name=l_name,
            line_id=l_id,
            mobile_phone=phone,
            message=msg
        )
        new_contact.save()  # ยืนยันการบันทึกลง MySQL
        
        # ส่งค่า success เพื่อแจ้งเตือนว่าส่งข้อมูลสำเร็จแล้ว
        return render(request, 'contact.html', {'success': True})
    
    # กรณีเปิดหน้าเว็บปกติ (GET)
    return render(request, 'contact.html')

# ฟังก์ชันสำหรับหน้า Shop: ดึงข้อมูลสินค้าจากฐานข้อมูลมาแสดง
def shop(request):
    # ดึงข้อมูลสินค้าทั้งหมดจากตาราง products ใน MySQL
    all_products = Product.objects.all()
    
    # ส่งข้อมูลสินค้า (all_products) ไปยังไฟล์ shop.html
    return render(request, 'shop.html', {'products': all_products})