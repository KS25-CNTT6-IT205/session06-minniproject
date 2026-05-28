qty_laptop = 0
qty_phone = 0
qty_tablet = 0

while True:
    print()
    print("="*50)
    print("1. Xem báo cáo tồn kho hiện tại\n" \
    "2. Nhập kho\n" \
    "3. Xuất kho\n" \
    "4. Cảnh báo hàng tồn kho thấp\n" \
    "5. Thoát chương trình")
    choice = int(input('Mời bạn chọn chức năng: '))

    match choice:
        case 1:
            print(f'Số lượng tồn kho của laptop hiện đang là: [{qty_laptop}]:', end=' ')
            for i in range(qty_laptop):
                print('*',end='')
            print()
            print(f'Số lượng tồn kho của phone hiện đang là: [{qty_phone}]:', end=' ')
            for i in range(qty_phone):
                print('*',end='')
            print()
            print(f'Số lượng tồn kho của tablet hiện đang là: [{qty_tablet}]:', end=' ')
            for i in range(qty_tablet):
                print('*',end='')
            print()
        case 2:
            while True:
                type_of_goods = int(input('1-Laptop\n' \
                '2-Phone\n' \
                '3-Tablet\n' \
                'Nhập loại hàng bạn muốn thêm: '))
                
                if type_of_goods == 1:
                    while True:
                        quantity_imported = int(input('Số lượng nhập kho cho laptop: '))
                        if quantity_imported >= 0:
                            break
                        print("Số lượng không được âm! Vui lòng nhập lại.")
                    qty_laptop += quantity_imported
                    print('Nhập kho thành công')
                    break
                    
                elif type_of_goods == 2:
                    while True:
                        quantity_imported = int(input('Số lượng nhập kho cho phone: '))
                        if quantity_imported >= 0:
                            break
                        print("Số lượng không được âm! Vui lòng nhập lại.")
                    qty_phone += quantity_imported
                    print('Nhập kho thành công')
                    break
                    
                elif type_of_goods == 3:
                    while True:
                        quantity_imported = int(input('Số lượng nhập kho cho tablet: '))
                        if quantity_imported >= 0:
                            break
                        print("Số lượng không được âm! Vui lòng nhập lại.")
                    qty_tablet += quantity_imported
                    print('Nhập kho thành công')
                    break
                    
                else:
                    print('Giá trị bạn vừa nhập không hợp lệ!!')
        case 3:
            while True:
                type_of_goods = int(input('1-Laptop\n' \
                '2-Phone\n' \
                '3-Tablet\n' \
                'Nhập loại hàng bạn muốn xuất: '))
                
                if type_of_goods == 1:
                    while True:
                        quantity_exported = int(input('Số lượng xuất kho cho laptop: '))
                        if quantity_exported < 0:
                            print("Số lượng không được âm! Vui lòng nhập lại.")
                        elif quantity_exported > qty_laptop:
                            print(f"Không đủ hàng tồn kho! Hiện tại chỉ còn [{qty_laptop}] laptop.")
                        else:
                            break 
                    
                    qty_laptop -= quantity_exported
                    print('Xuất kho thành công')
                    break 
                    
                elif type_of_goods == 2:
                    while True:
                        quantity_exported = int(input('Số lượng xuất kho cho phone: '))
                        if quantity_exported < 0:
                            print("Số lượng không được âm! Vui lòng nhập lại.")
                        elif quantity_exported > qty_phone:
                            print(f"Không đủ hàng tồn kho! Hiện tại chỉ còn [{qty_phone}] phone.")
                        else:
                            break
                    
                    qty_phone -= quantity_exported
                    print('Xuất kho thành công')
                    break
                    
                elif type_of_goods == 3:
                    while True:
                        quantity_exported = int(input('Số lượng xuất kho cho tablet: '))
                        if quantity_exported < 0:
                            print("Số lượng không được âm! Vui lòng nhập lại.")
                        elif quantity_exported > qty_tablet:
                            print(f"Không đủ hàng tồn kho! Hiện tại chỉ còn [{qty_tablet}] tablet.")
                        else:
                            break
                    
                    qty_tablet -= quantity_exported
                    print('Xuất kho thành công')
                    break
                    
                else:
                    print('Giá trị bạn vừa nhập không hợp lệ!!')
        case 4:
            print("--- KIỂM TRA HÀNG TỒN KHO THẤP ---")
            has_low_stock = False 
            if qty_laptop < 10:
                print(f"[CẢNH BÁO] Mặt hàng laptop sắp hết (Chỉ còn {qty_laptop} sản phẩm)")
                has_low_stock = True
                
            if qty_phone < 10:
                print(f"[CẢNH BÁO] Mặt hàng phone sắp hết (Chỉ còn {qty_phone} sản phẩm)")
                has_low_stock = True
                
            if qty_tablet < 10:
                print(f"[CẢNH BÁO] Mặt hàng tablet sắp hết (Chỉ còn {qty_tablet} sản phẩm)")
                has_low_stock = True
            if not has_low_stock:
                print("Tất cả các mặt hàng đều an toàn (Tồn kho >= 10).")
        case 5:
            print('THOÁT CHƯƠNG TRÌNH!!')
            break
        case _:
            print('Chức năng bạn chọn không tồn tại!!')