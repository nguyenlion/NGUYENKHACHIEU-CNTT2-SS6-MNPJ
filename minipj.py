while True:
    print('===== MENU =====')
    print('1. Xem bao cao ton kho')
    print('2. Nhap kho')
    print('3. Xuat kho')
    print('4. Canh bao hang ton kho thap')
    print('5. Thoat chuong trinh')
    print('================')
    choice = int(input('Nhap lua chon cua ban: '))

    laptop = 10
    phone = 20
    tablet = 30

    if choice == 1:
        print('Laptop: ', end = '')
        for i in range(laptop):
            print('*', end = '')
        print()

        print('Phone: ', end = '')
        for i in range(phone):
            print('*', end = '')
        print()

        print('Tablet: ', end = '')
        for i in range(tablet):
            print('*', end = '')
        print()

    elif choice == 2:
        print('Ban muon nhap vao san pham nao ?')
        print('1. Laptop')
        print('2. Phone')
        print('3. Tablet')
        print('----------------------------')

        sucess = False
        while True:
            product_choice = int(input('Nhap lua chon cua ban: '))

            if product_choice == 1 or product_choice == 2 or product_choice == 3:
                break
            else:
                print("Lua chon khong hop le. Vui long nhap lai")
        while True:
            quantity = int(input('Nhap so luong muon nhap vao kho: '))

            if quantity < 0:
                print('So luong khong hop le. Vui long nhap lai')
            else: 
                break

        if product_choice == 1:
            laptop += quantity
            sucess = True
        elif product_choice == 2:
            phone += quantity
            sucess = True
        else:
            tablet += quantity
            sucess = True

        if sucess:
            print('Nhap kho thanh cong !')
        
    elif choice == 3:
        print('Ban muon xuat kho vao san pham nao ?')
        print('1. Laptop')
        print('2. Phone')
        print('3. Tablet')
        print('----------------------------')

        sucess = False
        while True:
            product_choice = int(input('Nhap lua chon cua ban: '))

            if product_choice == 1 or product_choice == 2 or product_choice == 3:
                break
            else:
                print("Lua chon khong hop le. Vui long nhap lai")
        while True:
            quantity = int(input('Nhap so luong muon nhap vao kho: '))

            if quantity < 0:
                print('So luong khong hop le. Vui long nhap lai')
            else: 
                break

        if quantity > laptop or quantity > tablet or quantity > phone:
            print('Khong du hang. Vui long nhap them hang !')
            continue

        if product_choice == 1:
            laptop -= quantity
            sucess = True
        elif product_choice == 2:
            phone -= quantity
            sucess = True
        else:
            tablet -= quantity
            sucess = True

        if sucess:
            print('Xuat kho thanh cong !')
    elif choice == 4:
        in_stock = True

        if laptop < 10:
            print(f'[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {laptop} sản phẩm)')
            in_stock = False
        if tablet < 10:
            print(f'[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {tablet} sản phẩm)')
            in_stock = False
        if phone < 10:
            print(f'[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {phone} sản phẩm)')
            in_stock = False

        if in_stock:
            print('Khong co san pham nao sap het hang !')
            
    elif choice == 5:
        print('Ban da thoat khoi chuong trinh !')
        break
    else:
        print('Lua chon khong hop le. Vui long nhap lai !')