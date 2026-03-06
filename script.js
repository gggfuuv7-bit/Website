// script.js

// 1. Mock Data Array
const products = [
    {
        id: 'p1',
        name: 'Silk Minimalist Gown',
        price: 299.00,
        originalPrice: 450.00,
        category: 'Dresses',
        isNew: true,
        isFlashSale: false,
        image1: 'assets/gown-1.jpg',
        image2: 'assets/gown-1.jpg', 
        sizes: ['XS', 'S', 'M', 'L'],
        colors: ['#ffffff', '#000000']
    },
    {
        id: 'p2',
        name: 'Botanical Sundress',
        price: 185.00,
        originalPrice: null,
        category: 'Dresses',
        isNew: false,
        isFlashSale: true,
        image1: 'assets/sundress-1.jpg',
        image2: 'assets/sundress-2.jpg', 
        sizes: ['S', 'M', 'L'],
        colors: ['#f2e8cf']
    },
    {
        id: 'p3',
        name: 'Iconic Trench Coat',
        price: 540.00,
        originalPrice: null,
        category: 'Outerwear',
        isNew: false,
        isFlashSale: false,
        image1: 'assets/trench-1.jpg',
        image2: 'assets/trench-1.jpg',
        sizes: ['S', 'M', 'L', 'XL'],
        colors: ['#caba9c']
    },
    {
        id: 'p4',
        name: 'Sculptural Handbag',
        price: 320.00,
        originalPrice: null,
        category: 'Accessories',
        isNew: false,
        isFlashSale: false,
        image1: 'assets/handbag-1.jpg',
        image2: 'assets/handbag-1.jpg',
        sizes: ['One Size'],
        colors: ['#ffffff', '#000000']
    },
    {
        id: 'p5',
        name: 'Oversized Cashmere',
        price: 410.00,
        originalPrice: null,
        category: 'Knitwear',
        isNew: false,
        isFlashSale: false,
        image1: 'assets/cashmere-1.jpg',
        image2: 'assets/cashmere-1.jpg',
        sizes: ['S', 'M', 'L'],
        colors: ['#aaaaaa', '#333333']
    },
    {
        id: 'p6',
        name: 'Structured Blazer',
        price: 280.00,
        originalPrice: null,
        category: 'Outerwear',
        isNew: false,
        isFlashSale: false,
        image1: 'assets/blazer-1.jpg',
        image2: 'assets/blazer-1.jpg',
        sizes: ['S', 'M', 'L', 'XL'],
        colors: ['#000080']
    },
    {
        id: 'p7',
        name: 'Sunset Maxi Dress',
        price: 215.00,
        originalPrice: null,
        category: 'Dresses',
        isNew: false,
        isFlashSale: false,
        image1: 'assets/maxi-1.jpg',
        image2: 'assets/maxi-1.jpg',
        sizes: ['XS', 'S', 'M', 'L'],
        colors: ['#ff4500']
    },
    {
        id: 'p8',
        name: 'Luxe Hoodie',
        price: 120.00,
        originalPrice: null,
        category: 'Knitwear',
        isNew: true,
        isFlashSale: false,
        image1: 'assets/hoodie-1.jpg',
        image2: 'assets/hoodie-1.jpg',
        sizes: ['S', 'M', 'L', 'XL'],
        colors: ['#2e4053']
    }
];

// 2. Global State & LocalStorage
let cart = JSON.parse(localStorage.getItem('luxury_cart')) || [];
let userSession = JSON.parse(localStorage.getItem('luxury_user')) || null;

function saveCart() {
    localStorage.setItem('luxury_cart', JSON.stringify(cart));
    updateCartIcon();
    renderCart();
}

function addToCart(productId, quantity = 1, size = null, color = null) {
    const product = products.find(p => p.id === productId);
    if (!product) return;

    size = size || product.sizes[0];
    color = color || product.colors[0];

    // Find if already in cart
    const existingItem = cart.find(item => item.id === productId && item.size === size && item.color === color);
    if (existingItem) {
        existingItem.quantity += quantity;
    } else {
        cart.push({ ...product, quantity, size, color });
    }
    
    saveCart();
    openCart();
}

function removeFromCart(index) {
    cart.splice(index, 1);
    saveCart();
}

function updateQuantity(index, newQty) {
    if (newQty < 1) return removeFromCart(index);
    cart[index].quantity = newQty;
    saveCart();
}

// 3. UI Interactions & DOM Manipulation
document.addEventListener('DOMContentLoaded', () => {
    initCartUI();
    initScrollAnimations();
    initSearch();
    updateCartIcon();
    initFlashSaleTimer();
});

// Cart Drawer UI
function initCartUI() {
    const cartIcons = document.querySelectorAll('.cart-toggle');
    const closeCartBtn = document.getElementById('close-cart');
    const cartOverlay = document.getElementById('cart-overlay');
    const cartDrawer = document.getElementById('cart-drawer');

    if (!cartDrawer) return;

    cartIcons.forEach(icon => {
        icon.addEventListener('click', (e) => {
            e.preventDefault();
            cartDrawer.classList.add('open');
            cartOverlay.classList.add('open');
            renderCart();
        });
    });

    const closeCart = () => {
        cartDrawer.classList.remove('open');
        cartOverlay.classList.remove('open');
    };

    if (closeCartBtn) closeCartBtn.addEventListener('click', closeCart);
    if (cartOverlay) cartOverlay.addEventListener('click', closeCart);
}

function openCart() {
    document.getElementById('cart-drawer')?.classList.add('open');
    document.getElementById('cart-overlay')?.classList.add('open');
}

function updateCartIcon() {
    const badges = document.querySelectorAll('.cart-badge');
    const totalItems = cart.reduce((sum, item) => sum + item.quantity, 0);
    badges.forEach(badge => {
        badge.innerText = totalItems;
        badge.style.display = totalItems > 0 ? 'flex' : 'none';
    });
}

function renderCart() {
    const cartItemsContainer = document.getElementById('cart-items');
    const cartSubtotalEl = document.getElementById('cart-subtotal');
    if (!cartItemsContainer) return;

    if (cart.length === 0) {
        cartItemsContainer.innerHTML = '<div class="text-center py-10 text-gray-500">Your bag is empty.</div>';
        if (cartSubtotalEl) cartSubtotalEl.innerText = '$0.00';
        return;
    }

    let subtotal = 0;
    cartItemsContainer.innerHTML = cart.map((item, index) => {
        subtotal += item.price * item.quantity;
        return `
            <div class="flex gap-4 py-4 border-b animate-[fadeIn_0.3s_ease-in-out]">
                <img src="${item.image1}" alt="${item.name}" class="w-20 h-24 object-cover rounded-md bg-gray-100">
                <div class="flex-1 flex flex-col justify-between">
                    <div class="flex justify-between">
                        <h4 class="font-medium text-sm w-3/4">${item.name}</h4>
                        <span class="font-semibold text-[--primary-color]">$${(item.price * item.quantity).toFixed(2)}</span>
                    </div>
                    <p class="text-xs text-gray-500">Size: ${item.size}</p>
                    <div class="flex justify-between items-center mt-2">
                        <div class="flex items-center border rounded-md">
                            <button onclick="updateQuantity(${index}, ${item.quantity - 1})" class="px-2 py-1 text-gray-500 hover:text-black">-</button>
                            <span class="px-2 text-sm">${item.quantity}</span>
                            <button onclick="updateQuantity(${index}, ${item.quantity + 1})" class="px-2 py-1 text-gray-500 hover:text-black">+</button>
                        </div>
                        <button onclick="removeFromCart(${index})" class="text-xs text-gray-400 hover:text-red-500 underline">Remove</button>
                    </div>
                </div>
            </div>
        `;
    }).join('');

    if (cartSubtotalEl) cartSubtotalEl.innerText = `$${subtotal.toFixed(2)}`;
}

// Global Scroll & Intersection Observer for Animations
function initScrollAnimations() {
    const reveals = document.querySelectorAll('.reveal');
    const header = document.getElementById('main-header');

    // Header scroll background
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            header?.classList.add('bg-white', 'shadow-md', 'text-black');
            header?.classList.remove('bg-transparent', 'text-white');
        } else {
            header?.classList.add('bg-transparent', 'text-white');
            header?.classList.remove('bg-white', 'shadow-md', 'text-black');
        }
    });

    const revealOnScroll = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('active');
                observer.unobserve(entry.target);
            }
        });
    }, { rootMargin: '0px 0px -50px 0px' });

    reveals.forEach(reveal => revealOnScroll.observe(reveal));
}

// Search Logic
function initSearch() {
    const searchInput = document.getElementById('desk-search');
    const searchDropdown = document.getElementById('search-dropdown');
    const searchResults = document.getElementById('search-results');

    if (!searchInput || !searchDropdown) return;

    searchInput.addEventListener('input', (e) => {
        const query = e.target.value.toLowerCase();
        if (query.length < 2) {
            searchDropdown.classList.remove('active');
            return;
        }

        const filtered = products.filter(p => 
            p.name.toLowerCase().includes(query) || 
            p.category.toLowerCase().includes(query)
        );

        searchDropdown.classList.add('active');
        
        if (filtered.length === 0) {
            searchResults.innerHTML = '<p class="p-4 text-sm text-gray-500 text-center">No products found.</p>';
        } else {
            searchResults.innerHTML = filtered.slice(0, 5).map(item => `
                <a href="product.html?id=${item.id}" class="flex items-center gap-3 p-3 hover:bg-gray-50 transition">
                    <img src="${item.image1}" class="w-12 h-12 object-cover rounded">
                    <div>
                        <h5 class="text-sm font-medium">${item.name}</h5>
                        <span class="text-[--primary-color] text-xs font-semibold">$${item.price.toFixed(2)}</span>
                    </div>
                </a>
            `).join('');
        }
    });

    // Close on click outside
    document.addEventListener('click', (e) => {
        if (!searchInput.contains(e.target) && !searchDropdown.contains(e.target)) {
            searchDropdown.classList.remove('active');
        }
    });
}

// Flash Sale Timer
function initFlashSaleTimer() {
    const hoursEl = document.getElementById('flash-hours');
    const minsEl = document.getElementById('flash-mins');
    const secsEl = document.getElementById('flash-secs');

    if (!hoursEl || !minsEl || !secsEl) return;

    let endTime = new Date();
    endTime.setHours(endTime.getHours() + 10);

    setInterval(() => {
        const now = new Date();
        const distance = endTime - now;

        if (distance < 0) return;

        const h = Math.floor((distance % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
        const m = Math.floor((distance % (1000 * 60 * 60)) / (1000 * 60));
        const s = Math.floor((distance % (1000 * 60)) / 1000);

        hoursEl.innerText = h.toString().padStart(2, '0');
        minsEl.innerText = m.toString().padStart(2, '0');
        secsEl.innerText = s.toString().padStart(2, '0');
    }, 1000);
}
