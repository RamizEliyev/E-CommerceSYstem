import os
os.environ["GRADIO_ANALYTICS_ENABLED"] = "False"
os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["NO_PROXY"] = "127.0.0.1,localhost"

import io
from contextlib import redirect_stdout
import gradio as gr

from services.authService import AuthService
from services.cartService import CartService
from services.categoryService import CategoryService
from services.orderService import OrderService
from services.productService import ProductService
from services.userService import UserService
from utils.validators import Validator

auth_service = AuthService()
category_service = CategoryService()
product_service = ProductService()
cart_service = CartService()
order_service = OrderService()
user_service = UserService()


def run_service(func, *args, **kwargs):
    buf = io.StringIO()
    with redirect_stdout(buf):
        res = func(*args, **kwargs)
    msg = buf.getvalue().strip()
    return res, msg


def ui_register(name, surname, email, password, confirm):
    if not Validator.validate_name(name) or not Validator.validate_name(surname):
        return "Xəta: Ad və soyad boş ola bilməz!"
    if password != confirm:
        return "Xəta: Şifrələr uyğun gəlmir!"
    ok, msg = run_service(auth_service.register, name, surname, email, password)
    return msg or ("Qeydiyyat uğurludur!" if ok else "Qeydiyyat alınmadı!")


def ui_login(email, password):
    user, msg = run_service(auth_service.login, email, password)
    if not user:
        return msg or "Giriş alınmadı!", None
    return f"{msg} | İstifadəçi: {user['name']} {user['surname']} (ID: {user['id']}, Rol: {user['role']})", user


def get_categories():
    return [[c["id"], c["name"], c.get("description", "")] for c in category_service.get_all_categories()]


def ui_add_category(name, description):
    _, msg = run_service(category_service.add_category, name, description or "")
    return msg, get_categories()


def get_products():
    return [
        [p["id"], p["name"], p["price"], p["stock"], p["category_id"], p.get("description", "")]
        for p in product_service.get_all_products()
    ]


def ui_add_product(name, description, price, stock, category_id):
    if price is None or not Validator.validate_price(price):
        return "Xəta: Qiymət 0-dan böyük olmalıdır!", get_products()
    if stock is None or not Validator.validate_stock(stock):
        return "Xəta: Stok 0 və ya böyük olmalıdır!", get_products()
    if category_id is None:
        return "Xəta: Kateqoriya ID daxil edin!", get_products()

    cats = category_service.get_all_categories()
    if not any(str(c["id"]) == str(int(category_id)) for c in cats):
        return f"Xəta: ID={int(category_id)} kateqoriya tapılmadı!", get_products()

    _, msg = run_service(
        product_service.add_product,
        name,
        description or "",
        float(price),
        int(stock),
        int(category_id),
    )
    return msg, get_products()


def get_cart_data(user):
    if not user:
        return [], "Ümumi məbləğ: 0"
    cart = cart_service.get_cart(user["id"])
    rows = []
    total_sum = 0
    for item in cart.get("items", []):
        p = product_service.get_product(item["product_id"])
        name = p["name"] if p else f"Məhsul #{item['product_id']}"
        price = p["price"] if p else 0
        sub = price * item["quantity"]
        total_sum += sub
        rows.append([item["product_id"], name, price, item["quantity"], sub])
    return rows, f"Ümumi məbləğ: {total_sum}"


def ui_add_cart(user, pid, qty):
    if not user:
        return "Əvvəlcə Login bölməsindən daxil olun!", [], "Ümumi məbləğ: 0"
    if pid is None or qty is None or not Validator.validate_quantity(qty):
        rows, tot = get_cart_data(user)
        return "Xəta: Düzgün Məhsul ID və miqdar yazın!", rows, tot
    _, msg = run_service(cart_service.add_to_cart, user["id"], int(pid), int(qty))
    rows, tot = get_cart_data(user)
    return msg, rows, tot


def ui_view_cart(user):
    if not user:
        return "Əvvəlcə daxil olun!", [], "Ümumi məbləğ: 0"
    rows, tot = get_cart_data(user)
    return "Səbət yeniləndi.", rows, tot


def ui_clear_cart(user):
    if not user:
        return "Əvvəlcə daxil olun!", [], "Ümumi məbləğ: 0"
    _, msg = run_service(cart_service.clear_cart, user["id"])
    rows, tot = get_cart_data(user)
    return msg, rows, tot


def get_my_orders(user):
    if not user:
        return []
    return [
        [o["id"], o["status"], o["total"], o["created_at"], len(o.get("items", []))]
        for o in order_service.get_customer_orders(user["id"])
    ]


def ui_create_order(user):
    if not user:
        return "Əvvəlcə daxil olun!", [], "Ümumi məbləğ: 0", []
    _, msg = run_service(order_service.create_order, user["id"])
    rows, tot = get_cart_data(user)
    return msg, rows, tot, get_my_orders(user)


def get_all_orders():
    return [
        [o["id"], o["customer_id"], o["status"], o["total"], o["created_at"]]
        for o in order_service.get_all_orders()
    ]


def ui_update_order(user, order_id, status):
    if not user or user.get("role") != "admin":
        return "Bu əməliyyat yalnız Admin üçündür!", get_all_orders()
    if order_id is None:
        return "Sifariş ID daxil edin!", get_all_orders()
    _, msg = run_service(order_service.update_order_status, int(order_id), status)
    return msg, get_all_orders()


with gr.Blocks(title="E-Commerce System") as demo:
    user_state = gr.State(None)
    gr.Markdown("# E-Commerce Management System")

    with gr.Tab("1. Qeydiyyat & Giriş"):
        with gr.Row():
            with gr.Column():
                gr.Markdown("### Qeydiyyat")
                r_name = gr.Textbox(label="Ad")
                r_surname = gr.Textbox(label="Soyad")
                r_email = gr.Textbox(label="Email")
                r_pass = gr.Textbox(label="Şifrə", type="password")
                r_conf = gr.Textbox(label="Şifrə təsdiqi", type="password")
                r_btn = gr.Button("Qeydiyyatdan keç")
                r_out = gr.Textbox(label="Nəticə", interactive=False)
                r_btn.click(ui_register, [r_name, r_surname, r_email, r_pass, r_conf], r_out)

            with gr.Column():
                gr.Markdown("### Giriş")
                l_email = gr.Textbox(label="Email")
                l_pass = gr.Textbox(label="Şifrə", type="password")
                l_btn = gr.Button("Daxil ol")
                l_out = gr.Textbox(label="Status", interactive=False)
                l_btn.click(ui_login, [l_email, l_pass], [l_out, user_state])

    with gr.Tab("2. Kateqoriya & Məhsullar"):
        with gr.Row():
            with gr.Column():
                c_name = gr.Textbox(label="Kateqoriya adı")
                c_desc = gr.Textbox(label="Təsvir")
                c_btn = gr.Button("Kateqoriya əlavə et")
                c_ref = gr.Button("Kateqoriyaları göstər")
                c_out = gr.Textbox(label="Status", interactive=False)
                c_tbl = gr.Dataframe(headers=["ID", "Ad", "Təsvir"], interactive=False)
                c_btn.click(ui_add_category, [c_name, c_desc], [c_out, c_tbl])
                c_ref.click(get_categories, outputs=c_tbl)

            with gr.Column():
                p_name = gr.Textbox(label="Məhsul adı")
                p_desc = gr.Textbox(label="Təsvir")
                p_price = gr.Number(label="Qiymət", value=10.0)
                p_stock = gr.Number(label="Stok", value=5, precision=0)
                p_cat = gr.Number(label="Kateqoriya ID", value=1, precision=0)
                p_btn = gr.Button("Məhsul əlavə et")
                p_ref = gr.Button("Məhsulları göstər")
                p_out = gr.Textbox(label="Status", interactive=False)

        p_tbl = gr.Dataframe(
            headers=["ID", "Ad", "Qiymət", "Stok", "Kateqoriya ID", "Təsvir"],
            interactive=False,
        )
        p_btn.click(ui_add_product, [p_name, p_desc, p_price, p_stock, p_cat], [p_out, p_tbl])
        p_ref.click(get_products, outputs=p_tbl)

    with gr.Tab("3. Səbət & Sifariş"):
        with gr.Row():
            pid_in = gr.Number(label="Məhsul ID", precision=0)
            qty_in = gr.Number(label="Miqdar", value=1, precision=0)
        with gr.Row():
            b_add = gr.Button("Səbətə əlavə et")
            b_view = gr.Button("Səbəti yenilə")
            b_clr = gr.Button("Səbəti boşalt")
            b_ord = gr.Button("Sifariş yarat", variant="primary")
        c_msg = gr.Textbox(label="Status", interactive=False)
        c_tot = gr.Textbox(label="Cəm", value="Ümumi məbləğ: 0", interactive=False)
        cart_tbl = gr.Dataframe(headers=["Məhsul ID", "Ad", "Qiymət", "Miqdar", "Cəm"], interactive=False)
        ord_tbl = gr.Dataframe(headers=["Sifariş ID", "Status", "Məbləğ", "Tarix", "Məhsul sayı"], interactive=False)

        b_add.click(ui_add_cart, [user_state, pid_in, qty_in], [c_msg, cart_tbl, c_tot])
        b_view.click(ui_view_cart, [user_state], [c_msg, cart_tbl, c_tot])
        b_clr.click(ui_clear_cart, [user_state], [c_msg, cart_tbl, c_tot])
        b_ord.click(ui_create_order, [user_state], [c_msg, cart_tbl, c_tot, ord_tbl])

    with gr.Tab("4. Admin Sifarişlər"):
        with gr.Row():
            oid_in = gr.Number(label="Sifariş ID", precision=0)
            st_in = gr.Dropdown(["Gözləyir", "Təsdiqləndi", "Göndərildi", "Tamamlandi"], value="Təsdiqləndi", label="Status")
        with gr.Row():
            b_upd = gr.Button("Statusu yenilə")
            b_all = gr.Button("Bütün sifarişləri göstər")
        a_msg = gr.Textbox(label="Nəticə", interactive=False)
        all_tbl = gr.Dataframe(headers=["Sifariş ID", "Müştəri ID", "Status", "Məbləğ", "Tarix"], interactive=False)
        b_upd.click(ui_update_order, [user_state, oid_in, st_in], [a_msg, all_tbl])
        b_all.click(get_all_orders, outputs=all_tbl)


if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=7860, share=False)