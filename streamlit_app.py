import streamlit as st

st.set_page_config(
    page_title="ThreadCo | Online Clothing Store",
    page_icon="👗",
    layout="wide",
    initial_sidebar_state="expanded",
)

PRODUCTS = [
    {"id": 1,  "name": "Classic White Tee",         "category": "Men",   "price": 24.99,  "sizes": ["S","M","L","XL"],          "colors": ["White","Gray","Black"],    "image": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400&q=80", "tag": "Bestseller"},
    {"id": 2,  "name": "Slim Fit Chinos",           "category": "Men",   "price": 59.99,  "sizes": ["28","30","32","34","36"],   "colors": ["Beige","Navy","Olive"],    "image": "https://images.unsplash.com/photo-1473966968600-fa801b869a1a?w=400&q=80", "tag": ""},
    {"id": 3,  "name": "Denim Jacket",              "category": "Men",   "price": 89.99,  "sizes": ["S","M","L","XL"],          "colors": ["Blue","Black"],            "image": "https://images.unsplash.com/photo-1551537482-f2075a1d41f2?w=400&q=80", "tag": "New"},
    {"id": 4,  "name": "Merino Wool Sweater",       "category": "Men",   "price": 79.99,  "sizes": ["S","M","L","XL","XXL"],    "colors": ["Charcoal","Cream","Navy"], "image": "https://images.unsplash.com/photo-1620799140408-edc6dcb6d633?w=400&q=80", "tag": ""},
    {"id": 5,  "name": "Linen Shirt",               "category": "Men",   "price": 49.99,  "sizes": ["S","M","L","XL"],          "colors": ["White","Blue","Sand"],     "image": "https://images.unsplash.com/photo-1596755094514-f87e34085b2c?w=400&q=80", "tag": "Sale"},
    {"id": 6,  "name": "Cargo Shorts",              "category": "Men",   "price": 39.99,  "sizes": ["28","30","32","34"],        "colors": ["Khaki","Olive","Black"],   "image": "https://images.unsplash.com/photo-1591195853828-11db59a44f43?w=400&q=80", "tag": ""},
    {"id": 7,  "name": "Floral Wrap Dress",         "category": "Women", "price": 69.99,  "sizes": ["XS","S","M","L","XL"],     "colors": ["Pink","Blue","Green"],     "image": "https://images.unsplash.com/photo-1572804013309-59a88b7e92f1?w=400&q=80", "tag": "Bestseller"},
    {"id": 8,  "name": "High-Rise Skinny Jeans",    "category": "Women", "price": 64.99,  "sizes": ["24","26","28","30","32"],   "colors": ["Blue","Black","White"],    "image": "https://images.unsplash.com/photo-1541099649105-f69ad21f3246?w=400&q=80", "tag": ""},
    {"id": 9,  "name": "Cashmere Cardigan",         "category": "Women", "price": 99.99,  "sizes": ["XS","S","M","L"],          "colors": ["Blush","Ivory","Sage"],    "image": "https://images.unsplash.com/photo-1434389677669-e08b4cac3105?w=400&q=80", "tag": "New"},
    {"id": 10, "name": "Pleated Midi Skirt",        "category": "Women", "price": 54.99,  "sizes": ["XS","S","M","L","XL"],     "colors": ["Mauve","Black","Cream"],   "image": "https://images.unsplash.com/photo-1583496661160-fb5218afa9a3?w=400&q=80", "tag": ""},
    {"id": 11, "name": "Blazer",                    "category": "Women", "price": 119.99, "sizes": ["XS","S","M","L"],          "colors": ["Black","Camel","White"],   "image": "https://images.unsplash.com/photo-1548624313-0396c75e4b1a?w=400&q=80", "tag": "Sale"},
    {"id": 12, "name": "Silk Blouse",               "category": "Women", "price": 74.99,  "sizes": ["XS","S","M","L","XL"],     "colors": ["Champagne","Navy","Red"],  "image": "https://images.unsplash.com/photo-1485462537746-965f33f7f6a7?w=400&q=80", "tag": ""},
    {"id": 13, "name": "Graphic Tee",               "category": "Kids",  "price": 19.99,  "sizes": ["4Y","6Y","8Y","10Y","12Y"],"colors": ["White","Yellow","Blue"],   "image": "https://images.unsplash.com/photo-1519238263530-99bdd11df2ea?w=400&q=80", "tag": "Bestseller"},
    {"id": 14, "name": "Denim Overalls",            "category": "Kids",  "price": 44.99,  "sizes": ["4Y","6Y","8Y","10Y"],      "colors": ["Blue","Pink"],             "image": "https://images.unsplash.com/photo-1471286174890-9c112ffca5b4?w=400&q=80", "tag": ""},
    {"id": 15, "name": "Hooded Sweatshirt",         "category": "Kids",  "price": 34.99,  "sizes": ["4Y","6Y","8Y","10Y","12Y"],"colors": ["Gray","Red","Navy"],       "image": "https://images.unsplash.com/photo-1502781252888-9143ba7f074e?w=400&q=80", "tag": "New"},
    {"id": 16, "name": "Leggings (3-pack)",         "category": "Kids",  "price": 29.99,  "sizes": ["4Y","6Y","8Y","10Y"],      "colors": ["Multi"],                   "image": "https://images.unsplash.com/photo-1519278409-1f56fdda7fe5?w=400&q=80", "tag": ""},
]

TAG_COLORS = {"Bestseller": "#2ecc71", "New": "#3498db", "Sale": "#e74c3c"}

def init_state():
    defaults = {"cart": {}, "page": "Shop", "search": "", "order_placed": False}
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

def cart_count():
    return sum(v["qty"] for v in st.session_state.cart.values())

def cart_total():
    total = 0.0
    for pid, item in st.session_state.cart.items():
        prod = next(p for p in PRODUCTS if p["id"] == item["product_id"])
        total += prod["price"] * item["qty"]
    return total

def add_to_cart(product_id, size, color):
    key = f"{product_id}_{size}_{color}"
    if key in st.session_state.cart:
        st.session_state.cart[key]["qty"] += 1
    else:
        st.session_state.cart[key] = {"product_id": product_id, "qty": 1, "size": size, "color": color}

def remove_from_cart(key):
    st.session_state.cart.pop(key, None)

def navigate(page):
    st.session_state.page = page
    st.rerun()

st.markdown("""
<style>
[data-testid="stAppViewContainer"] { background: #f8f6f2; }
[data-testid="stSidebar"] { background: #1a1a2e; }
[data-testid="stSidebar"] * { color: #eee !important; }
.top-bar { display: flex; align-items: center; justify-content: space-between; background: #1a1a2e; color: white; padding: 18px 32px; border-radius: 12px; margin-bottom: 28px; }
.top-bar .logo { font-size: 1.8rem; font-weight: 800; letter-spacing: 2px; }
.top-bar .tagline { font-size: 0.85rem; color: #aaa; margin-top: 2px; }
.card { background: white; border-radius: 14px; overflow: hidden; box-shadow: 0 2px 12px rgba(0,0,0,.08); transition: transform .2s, box-shadow .2s; margin-bottom: 24px; }
.card:hover { transform: translateY(-4px); box-shadow: 0 8px 24px rgba(0,0,0,.13); }
.card img { width: 100%; height: 220px; object-fit: cover; }
.card-body { padding: 16px; }
.card-name { font-weight: 700; font-size: 1rem; margin-bottom: 4px; color: #1a1a2e; }
.card-price { font-size: 1.1rem; color: #e74c3c; font-weight: 600; }
.badge { display: inline-block; padding: 2px 10px; border-radius: 20px; font-size: 0.72rem; font-weight: 700; color: white; margin-bottom: 8px; }
.section-title { font-size: 1.6rem; font-weight: 800; color: #1a1a2e; margin-bottom: 6px; }
.section-sub { color: #888; margin-bottom: 22px; font-size: 0.95rem; }
.hero { background: linear-gradient(135deg, #1a1a2e 0%, #16213e 60%, #0f3460 100%); color: white; border-radius: 16px; padding: 60px 48px; margin-bottom: 36px; position: relative; overflow: hidden; }
.hero h1 { font-size: 2.8rem; font-weight: 900; margin-bottom: 12px; }
.hero p { font-size: 1.1rem; color: #ccc; max-width: 520px; }
.hero-accent { position: absolute; right: 60px; top: 30px; font-size: 8rem; opacity: .07; }
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 👗 ThreadCo")
    st.markdown("---")
    for p in ["Shop", "Cart", "About"]:
        label = f"🛍️ Shop" if p == "Shop" else (f"🛒 Cart ({cart_count()})" if p == "Cart" else "ℹ️ About")
        if st.button(label, key=f"nav_{p}", use_container_width=True):
            navigate(p)
    st.markdown("---")
    st.markdown("### Filters")
    category_filter = st.multiselect("Category", ["Men", "Women", "Kids"], default=["Men", "Women", "Kids"])
    price_range = st.slider("Price range ($)", 0, 150, (0, 150))
    search_query = st.text_input("Search products", placeholder="e.g. jacket…")
    show_sale = st.checkbox("Sale items only")
    st.markdown("---")
    st.caption("© 2026 ThreadCo. All rights reserved.")

st.markdown(f"""
<div class="top-bar">
  <div><div class="logo">THREADCO</div><div class="tagline">Premium clothing, delivered to your door.</div></div>
  <div style="font-size:1.4rem;">🛒 {cart_count()} item{"s" if cart_count()!=1 else ""} &nbsp;|&nbsp; ${cart_total():.2f}</div>
</div>
""", unsafe_allow_html=True)

if st.session_state.page == "Shop":
    st.markdown('<div class="hero"><div class="hero-accent">👗</div><h1>New Season.<br>New You.</h1><p>Discover our latest collection — timeless styles crafted for everyday comfort and confidence.</p></div>', unsafe_allow_html=True)
    filtered = [p for p in PRODUCTS if p["category"] in category_filter and price_range[0] <= p["price"] <= price_range[1] and (not show_sale or p["tag"] == "Sale") and (search_query.lower() in p["name"].lower() or search_query == "")]
    st.markdown(f'<div class="section-title">Our Collection</div><div class="section-sub">{len(filtered)} product{"s" if len(filtered)!=1 else ""} found</div>', unsafe_allow_html=True)
    if not filtered:
        st.info("No products match your filters. Try adjusting the sidebar options.")
    else:
        for cat in ["Men", "Women", "Kids"]:
            cat_products = [p for p in filtered if p["category"] == cat]
            if not cat_products:
                continue
            st.markdown(f"### {cat}")
            cols = st.columns(3)
            for i, prod in enumerate(cat_products):
                with cols[i % 3]:
                    badge_html = f'<span class="badge" style="background:{TAG_COLORS.get(prod["tag"], "#888")}">{prod["tag"]}</span>' if prod["tag"] else ""
                    st.markdown(f'<div class="card"><img src="{prod["image"]}" alt="{prod["name"]}"><div class="card-body">{badge_html}<div class="card-name">{prod["name"]}</div><div class="card-price">${prod["price"]:.2f}</div></div></div>', unsafe_allow_html=True)
                    with st.expander("Add to cart"):
                        size = st.selectbox("Size", prod["sizes"], key=f"size_{prod['id']}")
                        color = st.selectbox("Color", prod["colors"], key=f"color_{prod['id']}")
                        if st.button("🛒 Add to Cart", key=f"add_{prod['id']}", use_container_width=True):
                            add_to_cart(prod["id"], size, color)
                            st.success(f"Added {prod['name']} ({size}, {color}) to cart!")
                            st.rerun()

elif st.session_state.page == "Cart":
    if st.session_state.order_placed:
        st.balloons()
        st.markdown('<div style="text-align:center;padding:60px 20px"><div style="font-size:5rem">🎉</div><h1 style="color:#2ecc71">Order Placed!</h1><p style="font-size:1.1rem;color:#555">Thank you for shopping with ThreadCo.<br>You\'ll receive a confirmation email shortly.</p></div>', unsafe_allow_html=True)
        if st.button("Continue Shopping", use_container_width=True):
            st.session_state.order_placed = False
            st.session_state.cart = {}
            navigate("Shop")
    elif not st.session_state.cart:
        st.markdown('<div style="text-align:center;padding:60px 20px"><div style="font-size:4rem">🛒</div><h2 style="color:#1a1a2e">Your cart is empty</h2><p style="color:#888">Looks like you haven\'t added anything yet.</p></div>', unsafe_allow_html=True)
        if st.button("Browse Collection", use_container_width=True):
            navigate("Shop")
    else:
        st.markdown('<div class="section-title">Your Cart</div>', unsafe_allow_html=True)
        col_items, col_summary = st.columns([2, 1])
        with col_items:
            keys_to_remove = []
            for key, item in list(st.session_state.cart.items()):
                prod = next(p for p in PRODUCTS if p["id"] == item["product_id"])
                c1, c2, c3, c4 = st.columns([3, 1, 1, 1])
                with c1:
                    st.markdown(f'<div style="font-weight:700;color:#1a1a2e">{prod["name"]}</div><div style="font-size:.85rem;color:#888">Size: {item["size"]} | Color: {item["color"]}</div>', unsafe_allow_html=True)
                with c2:
                    new_qty = st.number_input("Qty", min_value=1, max_value=20, value=item["qty"], key=f"qty_{key}", label_visibility="collapsed")
                    st.session_state.cart[key]["qty"] = new_qty
                with c3:
                    st.markdown(f'<div style="padding-top:6px;font-weight:600;color:#e74c3c">${prod["price"]*new_qty:.2f}</div>', unsafe_allow_html=True)
                with c4:
                    if st.button("✕", key=f"del_{key}"):
                        keys_to_remove.append(key)
                st.divider()
            for k in keys_to_remove:
                remove_from_cart(k)
            if keys_to_remove:
                st.rerun()
        with col_summary:
            subtotal = cart_total()
            shipping = 0.0 if subtotal >= 75 else 5.99
            tax = subtotal * 0.08
            total = subtotal + shipping + tax
            st.markdown(f"""
            <div style="background:white;border-radius:14px;padding:24px;box-shadow:0 2px 12px rgba(0,0,0,.08)">
              <div style="font-size:1.2rem;font-weight:800;color:#1a1a2e;margin-bottom:16px">Order Summary</div>
              <div style="display:flex;justify-content:space-between;margin-bottom:8px"><span style="color:#555">Subtotal</span><span>${subtotal:.2f}</span></div>
              <div style="display:flex;justify-content:space-between;margin-bottom:8px"><span style="color:#555">Shipping</span><span>{"Free" if shipping==0 else f"${shipping:.2f}"}</span></div>
              <div style="display:flex;justify-content:space-between;margin-bottom:16px"><span style="color:#555">Tax (8%)</span><span>${tax:.2f}</span></div>
              <hr style="border:none;border-top:1px solid #eee;margin-bottom:16px">
              <div style="display:flex;justify-content:space-between;font-size:1.15rem;font-weight:800;color:#1a1a2e"><span>Total</span><span>${total:.2f}</span></div>
              <div style="background:{"#e8f8f0" if subtotal>=75 else "#fff8e1"};border-radius:8px;padding:10px 14px;margin-top:12px;font-size:.85rem;color:{"#1e8449" if subtotal>=75 else "#7d6608"}">
                {"✓ You qualify for free shipping!" if subtotal>=75 else f"Add ${75-subtotal:.2f} more for free shipping!"}
              </div>
            </div>
            """, unsafe_allow_html=True)
            st.markdown("### Checkout")
            with st.form("checkout_form"):
                st.text_input("Full Name", placeholder="Jane Doe")
                st.text_input("Email", placeholder="jane@example.com")
                st.text_input("Address", placeholder="123 Main St, City, Country")
                st.selectbox("Payment Method", ["Credit / Debit Card", "PayPal", "Apple Pay", "Google Pay"])
                if st.form_submit_button("Place Order", use_container_width=True):
                    st.session_state.order_placed = True
                    st.rerun()

elif st.session_state.page == "About":
    st.markdown('<div class="section-title">About ThreadCo</div><div class="section-sub">Our story, values, and commitment to you.</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    for col, icon, title, body in [
        (c1, "🌿", "Sustainable", "We use eco-friendly materials and ethical manufacturing practices to reduce our footprint."),
        (c2, "✂️", "Quality Craftsmanship", "Every piece is designed to last — timeless cuts, premium fabrics, and meticulous finishing."),
        (c3, "🚀", "Fast Shipping", "Orders ship within 24 hours. Free delivery on orders over $75."),
    ]:
        with col:
            st.markdown(f'<div style="background:white;border-radius:14px;padding:28px;text-align:center;box-shadow:0 2px 12px rgba(0,0,0,.07)"><div style="font-size:2.5rem;margin-bottom:12px">{icon}</div><div style="font-weight:800;font-size:1.1rem;color:#1a1a2e;margin-bottom:10px">{title}</div><div style="color:#666;font-size:.92rem">{body}</div></div>', unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("""
    **Founded in 2020**, ThreadCo started as a small boutique with a simple belief: everyone deserves great-looking clothes that don't cost a fortune or harm the planet.

    Today we ship to over 40 countries and carry hundreds of styles across men's, women's, and kids' categories.

    Have questions? Reach us at **hello@threadco.example.com**
    """)
