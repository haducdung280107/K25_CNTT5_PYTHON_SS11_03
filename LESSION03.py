product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]
while True:
    print("---HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY---")
    print("1.Hiển thị danh sách sản phẩm")
    print("2.Thêm sản phẩm mới")
    print("3.Cập nhật thông tin sản phẩm")
    print("4.Xóa sản phẩm theo mã")
    print("5.Thoát chương trình")
    choise=input("mời bạn nhập chức năng(1-5): ")
    if not choise.isdigit():
        print("lựa chọn không hợp lệ!!!")
        continue
    choise=int(choise)
    if choise<1 or choise>5:
        print("lựa chọn không hợp lệ!!!")
        continue

    if choise==1:
        if len(product_list)==0:
            print("Danh sách sản phẩm hiện đang trống")
            continue
        else:
            print("Danh sách sản phẩm hiện tại:")
            stt=0
            for item in product_list:
                id_product=item["product_id"]
                name_product=item["product_name"]
                unit_price=item["price"]
                quantity=item["quantity"]
                stt+=1
                print(f"{stt}. Mã SP: {id_product} | Tên: {name_product} | Giá: {unit_price} | Số lượng: {quantity}")
    elif choise==2:
        new_id_product=input("mời bạn nhập id sản phẩm: ").upper().strip()
        flag=1
        for item in product_list:
            if new_id_product==item["product_id"]:
                print("Mã sản phẩm bị trùng")
                flag=0
                break
            if flag==1:
                new_name=input("mời bạn nhập tên sản phẩm: ")
                while True:
                    try:
                        new_price = int(input("Mời bạn nhập giá sản phẩm: "))
                        if new_price <= 0:
                            print("Giá sản phẩm phải lớn hơn 0. Vui lòng nhập lại!")
                        else:
                            break
                    except ValueError:
                        print("Vui lòng nhập số nguyên hợp lệ!")
                while True:
                    try:
                        new_quantity = int(input("Mời bạn nhập số lượng sản phẩm: "))
                        if new_quantity <= 0:
                            print("Số lượng sản phẩm phải lớn hơn 0. Vui lòng nhập lại!")
                        else:
                            break
                    except ValueError:
                        print("Vui lòng nhập số nguyên hợp lệ!")

                new_product = {
                    "product_id":new_id_product,
                    "product_name":new_name,
                    "price":new_price,
                    "quantity":new_quantity
                    }
                product_list.append(new_product)
                print(f"Thêm sản phẩm {new_id_product} thành công")
    elif choise==3:
        update_id_product=input("mời nhập mã sản phẩm cần cập nhật : ").upper().strip()
        flag=1
        for item in product_list:
            if update_id_product==item["product_id"]:
                update_name=input("mời nhập tên sản phẩm: ")
                while True:
                    try:
                        update_price = int(input("Mời bạn nhập giá sản phẩm: "))
                        if update_price <= 0:
                            print("Giá sản phẩm phải lớn hơn 0. Vui lòng nhập lại!")
                        else:
                            break
                    except ValueError:
                        print("Vui lòng nhập số nguyên hợp lệ!")
                while True:
                    try:
                        update_quantity = int(input("Mời bạn nhập số lượng sản phẩm: "))
                        if update_quantity <= 0:
                            print("Số lượng sản phẩm phải lớn hơn 0. Vui lòng nhập lại!")
                        else:
                            break
                    except ValueError:
                        print("Vui lòng nhập số nguyên hợp lệ!")
                item["product_name"]=update_name
                item["price"]=update_price
                item["quantity"]=update_quantity
                flag=0
                break
        if flag==1:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")
    elif choise==4:
        delete_id_product=input("mời nhập mã sản phẩm cần xoá : ").upper().strip()
        flag=1
        for item in product_list:
            if delete_id_product==item["product_id"]:
                product_list.remove(item)
                flag=0
                break
        if flag==1:
            print("Không tìm thấy mã sản phẩm cần xoá!")

    elif choise==5:
        print("thoát chương trình")
        break
'''
Phân tích Input/Output:new_id_product,new_name,new_price,new_quantity,update_id_product,
update_name,update_price,update_quantity
Đề xuất giải pháp:for,if,flag,while
'''


