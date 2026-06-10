from turtle import bye


def menu ():
    print("""
==========================================
    QUAN LY KHO HANG - GROCERY STORE      
==========================================
1. Xem danh sách hàng tồn kho
2. Nhap them hang hoa moi
3. Cap nhat so luong ton kho theo ID
4. Thoat chuong trinh              
==========================================
""")

def validate_input(prompt:str, input_type: str = "string"):
    while True:
        user_input = input(prompt)
        if not user_input:
            print("Du lieu khong dc de trong, Nhap lai! ")
            continue

        if input_type == "int":
            try:
                value = int(user_input)
                if value < 0:
                    print("Du lieu ko phai so nguyen duong")
                    continue
                return value
            except ValueError:
                print("Du lieu ko hop le, Nhap lai!")
                continue
        return user_input

def display_product (inventory):
    if inventory == []:
        print("Kho hang dang trong")
        return
    print ("--- Danh sach hang ton kho ---")
    print (f"{"ID":<8} | {"Ten hang hoa":<8} | {"So luong ton":<5}")
    print("-" * 38)

    for product in inventory:
        print(f"{product.get('id').upper():<8} | {product.get('name'):<12} | {product.get('quantity'):<5}")

def add_product (inventory):
    id_prodduct = validate_input ("Nhap vao ma ID moi: ")
    for product in inventory:
        if (print(id_prodduct.lower() == product.get('id').lower())):
            print ("Ma cau thu trung lap, Nhap lai! ")
            break
        else:
            name_product = validate_input("Nhap vao ten san pham: ")
            quantity_product = validate_input("Nhap vao so luong")

            new_product = {
                'id': id_prodduct,
                'name': name_product,
                'quantity': quantity_product
            }
            inventory.append(new_product)
            break

def update_quantity(inventory):
    id_product = validate_input("Nhap ma ID can cap nhat: ")

    for product in inventory:
        if product.get("id").lower() == id_product.lower():
            print(f"San pham: {product.get('name')}")
            print(f"So luong hien tai: {product.get('quantity')}")

            new_quantity = validate_input(
                "Nhap so luong ton kho moi: ",
                "int"
            )

            product["quantity"] = new_quantity

            print("Cap nhat so luong thanh cong!")
            return

    print("Khong tim thay san pham voi ID nay!")

def main ():
    inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]
    while True:
        menu()
        choice = input("Hay nhap lua chon cua ban tu 1-4: ")
        match choice:
                case "1":
                    display_product (inventory)
                case "2":
                    add_product (inventory)               
                case "3":
                    update_quantity(inventory)
                case "4":
                    print("Da thoat chuong trinh!")
                    break
                case _:
                    print("Lua chon khong hop le! Vui long nhap lai")
main ()
    
