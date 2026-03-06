import os
import re

FOOTER_HTML = """    <!-- Global Footer -->
    <footer class="bg-[--secondary-color] text-white pt-24 pb-12 mt-24">
        <div class="container mx-auto px-6 lg:px-12">
            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-12 mb-16">
                <!-- Branding -->
                <div>
                    <a href="index.html" class="flex items-center gap-2 text-2xl font-bold tracking-tighter mb-6">
                        <i class="fa-solid fa-gem text-[--primary-color]"></i>
                        <span>LUXE FASHION</span>
                    </a>
                    <p class="text-gray-400 text-sm mb-6 leading-relaxed">Redefining modern luxury through sustainable practices and timeless craftsmanship. Join our journey into the future of fashion.</p>
                    <div class="flex gap-4">
                        <a href="https://instagram.com" class="w-10 h-10 rounded-full bg-white/10 flex items-center justify-center hover:bg-[--primary-color] hover:text-white transition"><i class="fa-brands fa-instagram"></i></a>
                        <a href="https://twitter.com" class="w-10 h-10 rounded-full bg-white/10 flex items-center justify-center hover:bg-[--primary-color] hover:text-white transition"><i class="fa-brands fa-twitter"></i></a>
                        <a href="https://tiktok.com" class="w-10 h-10 rounded-full bg-white/10 flex items-center justify-center hover:bg-[--primary-color] hover:text-white transition"><i class="fa-brands fa-tiktok"></i></a>
                    </div>
                </div>

                <!-- Links 1 -->
                <div>
                    <h4 class="font-bold mb-6 text-lg">Shop Collections</h4>
                    <ul class="space-y-3 text-gray-400 text-sm">
                        <li><a href="shop.html?category=new" class="hover:text-[--primary-color] transition">Women's New Arrivals</a></li>
                        <li><a href="shop.html?category=men" class="hover:text-[--primary-color] transition">Men's Essentials</a></li>
                        <li><a href="shop.html?category=accessories" class="hover:text-[--primary-color] transition">Luxury Accessories</a></li>
                        <li><a href="shop.html?category=collections" class="hover:text-[--primary-color] transition">Runway Collection</a></li>
                        <li><a href="shop.html?sale=true" class="hover:text-[--primary-color] transition">Limited Edition Drops</a></li>
                    </ul>
                </div>

                <!-- Links 2 -->
                <div>
                    <h4 class="font-bold mb-6 text-lg">Customer Care</h4>
                    <ul class="space-y-3 text-gray-400 text-sm">
                        <li><a href="contact.html" class="hover:text-[--primary-color] transition">Contact Us</a></li>
                        <li><a href="faq.html" class="hover:text-[--primary-color] transition">FAQ</a></li>
                        <li><a href="returns.html" class="hover:text-[--primary-color] transition">Returns &amp; Exchanges</a></li>
                        <li><a href="about.html" class="hover:text-[--primary-color] transition">About Us</a></li>
                        <li><a href="dashboard.html" class="hover:text-[--primary-color] transition">Order Tracking</a></li>
                    </ul>
                </div>

                <!-- Newsletter -->
                <div>
                    <h4 class="font-bold mb-6 text-lg">The Destination for Modern Luxury</h4>
                    <p class="text-gray-400 text-sm mb-4">Subscribe for early access to new collections and exclusive events.</p>
                    <form onsubmit="event.preventDefault(); alert('Subscribed!')" class="flex flex-col gap-3">
                        <input type="email" placeholder="Email Address" required class="bg-white/10 border border-white/20 rounded-md px-4 py-3 text-sm focus:outline-none focus:border-[--primary-color] text-white">
                        <button type="submit" class="btn-primary rounded-md px-4 py-3 font-bold uppercase text-sm tracking-wide">Subscribe</button>
                    </form>
                </div>
            </div>

            <div class="text-[10px] text-gray-600 border-t border-white/10 pt-8 mt-8 mb-8 text-justify leading-relaxed">
                <h1 class="font-bold text-gray-500 mb-2 text-xs">Premium Fashion Destination</h1>
                Luxe Fashion is the leading premium fashion retailer, curating global top designers. We specialize in contemporary luxury, avant-garde pieces, structured blazers, high-performance tailoring, and artisanal leather accessories. Our platform offers an immersive shopping experience featuring the latest autumn/winter trends...
            </div>

            <!-- Bottom -->
            <div class="flex flex-col md:flex-row justify-between items-center text-xs text-gray-500 gap-4">
                <p>&copy; 2024 LUXE Fashion Global Inc. All rights reserved.</p>
                <div class="flex gap-6">
                    <a href="index.html" class="hover:text-white transition">Homepage</a>
                    <a href="privacy.html" class="hover:text-white transition">Privacy Policy</a>
                    <a href="terms.html" class="hover:text-white transition">Terms &amp; Conditions</a>
                </div>
                <div class="flex gap-4 text-lg">
                    <i class="fa-brands fa-cc-visa opacity-50"></i>
                    <i class="fa-brands fa-cc-mastercard opacity-50"></i>
                    <i class="fa-solid fa-money-bill-wave opacity-50" title="Cash on Delivery"></i>
                </div>
            </div>
        </div>
    </footer>"""

PAGES = {
    'contact.html': ('Contact Us', '''<div class="max-w-3xl mx-auto"><h1 class="text-5xl font-black mb-6">Contact Us</h1><p class="text-gray-500 mb-8">Have a question or need assistance? Our customer care team is here to help.</p><form class="space-y-6" onsubmit="event.preventDefault(); alert('Message sent!');"><div class="grid grid-cols-1 md:grid-cols-2 gap-6"><div><label class="block text-sm font-bold mb-2">First Name</label><input type="text" class="w-full border p-3 rounded-md" required></div><div><label class="block text-sm font-bold mb-2">Last Name</label><input type="text" class="w-full border p-3 rounded-md" required></div></div><div><label class="block text-sm font-bold mb-2">Email Address</label><input type="email" class="w-full border p-3 rounded-md" required></div><div><label class="block text-sm font-bold mb-2">Message</label><textarea class="w-full border p-3 rounded-md h-32" required></textarea></div><button type="submit" class="btn-primary px-8 py-3 rounded-md font-bold text-sm tracking-wide">Send Message</button></form></div>'''),
    
    'terms.html': ('Terms and Conditions', '''<div class="max-w-4xl mx-auto prose prose-neutral"><h1 class="text-5xl font-black mb-8">Terms and Conditions</h1><p class="text-gray-500 mb-8">Last Updated: March 2024</p><h2 class="text-2xl font-bold mt-8 mb-4">1. Acceptance of Terms</h2><p class="mb-4">By accessing and using LUXE FASHION, you accept and agree to be bound by the terms and provision of this agreement.</p><h2 class="text-2xl font-bold mt-8 mb-4">2. Provision of Services</h2><p class="mb-4">We reserve the right to modify or discontinue the Service with or without notice to the user. We shall not be liable to you or any third party should we exercise our right to modify or discontinue the Service.</p><h2 class="text-2xl font-bold mt-8 mb-4">3. User Conduct</h2><p class="mb-4">You agree to use our website and services in a manner that complies with all applicable laws and regulations.</p></div>'''),
    
    'privacy.html': ('Privacy Policy', '''<div class="max-w-4xl mx-auto prose prose-neutral"><h1 class="text-5xl font-black mb-8">Privacy Policy</h1><p class="text-gray-500 mb-8">Last Updated: March 2024</p><h2 class="text-2xl font-bold mt-8 mb-4">1. Information We Collect</h2><p class="mb-4">We collect information that you provide directly to us, such as when you create an account, make a purchase, or contact customer support. This may include your name, email address, postal address, phone number, and payment information.</p><h2 class="text-2xl font-bold mt-8 mb-4">2. How We Use Your Information</h2><p class="mb-4">We use the information we collect to provide, maintain, and improve our services, communicate with you, process transactions, and personalize your experience.</p><h2 class="text-2xl font-bold mt-8 mb-4">3. Security</h2><p class="mb-4">We use reasonable measures to help protect your personal information from loss, theft, misuse, unauthorized access, disclosure, alteration, and destruction.</p></div>'''),
    
    'about.html': ('About Us', '''<div class="max-w-4xl mx-auto text-center"><h1 class="text-5xl font-black mb-6">Our World</h1><p class="text-xl text-gray-500 mb-12">Redefining modern luxury through sustainable practices and timeless craftsmanship.</p><img src="assets/hero-1.jpg" alt="About Hero" class="w-full h-96 object-cover rounded-2xl mb-12 shadow-md"><div class="grid grid-cols-1 md:grid-cols-2 gap-12 text-left"><div class="space-y-4"><h3 class="text-2xl font-bold">The Brand Heritage</h3><p class="text-gray-600 leading-relaxed">Founded with a vision to construct the modern wardrobe, LUXE FASHION represents the pinnacle of contemporary lifestyle. We believe in creating pieces that transcend seasonal trends.</p></div><div class="space-y-4"><h3 class="text-2xl font-bold">Sustainability Manifesto</h3><p class="text-gray-600 leading-relaxed">Our commitment to the environment is uncompromising. We source ethically, minimize waste, and ensure fair labor practices across our entire supply chain.</p></div></div></div>'''),
    
    'faq.html': ('Frequently Asked Questions', '''<div class="max-w-3xl mx-auto"><h1 class="text-5xl font-black mb-12 text-center">FAQ</h1><div class="space-y-6"><div class="border rounded-xl p-6 shadow-sm"><h3 class="text-xl font-bold mb-2">What is your shipping policy?</h3><p class="text-gray-600">We offer free standard shipping on all orders over $200. Express shipping is available for an additional fee.</p></div><div class="border rounded-xl p-6 shadow-sm"><h3 class="text-xl font-bold mb-2">How can I track my order?</h3><p class="text-gray-600">Once your order has shipped, you will receive an email with your tracking information. You can also view shipping details on your Member Dashboard.</p></div><div class="border rounded-xl p-6 shadow-sm"><h3 class="text-xl font-bold mb-2">Do you ship internationally?</h3><p class="text-gray-600">Yes, we ship to most countries worldwide. International shipping rates and times vary depending on the destination.</p></div></div></div>'''),

    'returns.html': ('Returns & Exchanges', '''<div class="max-w-3xl mx-auto"><h1 class="text-5xl font-black mb-8 text-center">Returns & Exchanges</h1><p class="text-gray-500 mb-12 text-center text-lg">We want you to be completely satisfied with your purchase.</p><div class="bg-gray-50 p-8 rounded-2xl mb-8"><h2 class="text-2xl font-bold mb-4">Return Policy</h2><ul class="list-disc pl-5 space-y-3 text-gray-600"><li>Returns must be initiated within 30 days of receiving your order.</li><li>Items must be unworn, unwashed, and have original tags attached.</li><li>Final sale items cannot be returned or exchanged.</li><li>Original shipping charges are non-refundable.</li></ul></div><div class="bg-gray-50 p-8 rounded-2xl"><h2 class="text-2xl font-bold mb-4">How to Return</h2><p class="text-gray-600 mb-4">To initiate a return, log into your Member Dashboard, select the order you wish to return, and follow the instructions to print a return shipping label.</p><button class="btn-primary px-6 py-2 rounded-md font-bold text-sm" onclick="window.location.href='dashboard.html'">Go to Dashboard</button></div></div>''')
}

TEMPLATE = """<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - LUXE FASHION</title>
    <!-- Tailwind CSS -->
    <script src="https://cdn.tailwindcss.com"></script>
    <script>
        tailwind.config = {{
            theme: {{
                extend: {{
                    colors: {{
                        primary: 'var(--primary-color)',
                        secondary: 'var(--secondary-color)',
                        accent: 'var(--accent-color)',
                        background: 'var(--bg-color)',
                    }},
                    fontFamily: {{
                        sans: ['Outfit', 'sans-serif'],
                    }}
                }}
            }}
        }}
    </script>
    <link rel="stylesheet" href="style.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
</head>
<body class="page-enter flex flex-col min-h-screen">
    <header class="py-4 bg-white shadow-sm sticky top-0 z-50">
        <div class="container mx-auto px-6 lg:px-12 flex justify-between items-center">
            <a href="index.html" class="flex items-center gap-2 text-2xl font-bold tracking-tighter">
                <i class="fa-solid fa-gem text-[--primary-color]"></i>
                <span class="text-black">LUXE FASHION</span>
            </a>
            
            <!-- Navigation Links -->
            <nav class="hidden md:flex gap-8 text-sm font-medium tracking-wide items-center">
                <a href="shop.html" class="hover:text-[--primary-color] transition">Shop</a>
                <a href="shop.html?category=new" class="hover:text-[--primary-color] transition">New Arrivals</a>
                <a href="shop.html?category=collections" class="hover:text-[--primary-color] transition">Collections</a>
            </nav>

            <div class="flex gap-6 items-center">
                <a href="login.html" class="hover:text-[--primary-color] transition" title="Account">
                    <i class="fa-regular fa-user text-xl"></i>
                </a>
                <a href="#" class="cart-toggle relative hover:text-[--primary-color] transition" title="Bag">
                    <i class="fa-solid fa-bag-shopping text-xl"></i>
                    <span class="cart-badge absolute -top-2 -right-2 bg-[--primary-color] text-white text-[10px] font-bold h-4 w-4 rounded-full flex items-center justify-center shadow-sm">0</span>
                </a>
            </div>
        </div>
    </header>

    <!-- Cart Drawer -->
    <div id="cart-overlay" class="cart-overlay"></div>
    <div id="cart-drawer" class="cart-drawer px-6 py-6 font-sans border-l">
        <div class="flex justify-between items-center mb-6 border-b pb-4">
            <h2 class="text-2xl font-bold tracking-tight">Your Bag</h2>
            <button id="close-cart" class="text-gray-400 hover:text-black transition"><i class="fa-solid fa-xmark text-xl"></i></button>
        </div>
        <div id="cart-items" class="flex-1 overflow-y-auto pr-2 space-y-4"></div>
        <div class="mt-6 border-t pt-4">
            <div class="flex justify-between items-center mb-2">
                <span class="text-gray-500">Subtotal</span>
                <span id="cart-subtotal" class="text-xl font-bold">$0.00</span>
            </div>
            <a href="checkout.html" class="btn-primary w-full block text-center py-4 rounded-md font-semibold text-lg tracking-wide">Proceed to Checkout</a>
        </div>
    </div>

    <!-- Main Content -->
    <main class="flex-grow container mx-auto px-6 lg:px-12 py-16">
        {content}
    </main>

{footer}

    <script src="script.js"></script>
</body>
</html>
"""

base_dir = r"c:\Users\RDP\Downloads\website"

# 1. Update existing footers
for file in os.listdir(base_dir):
    if file.endswith('.html'):
        path = os.path.join(base_dir, file)
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Replace footer
        new_content = re.sub(r'<footer[\s\S]*?</footer>', FOOTER_HTML, content)
        if new_content != content:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Updated footer in {file}")

# 2. Create new pages
for filename, (title, content) in PAGES.items():
    path = os.path.join(base_dir, filename)
    full_html = TEMPLATE.format(title=title, content=content, footer=FOOTER_HTML)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(full_html)
    print(f"Created {filename}")

print("Done!")
