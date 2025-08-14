class NasiPadangMenu:
    def __init__(self):
        self.menu = {
            'Rendang': 15000,
            'Ayam Bakar': 12000,
            'Ayam Goreng': 12000,
            'Ikan Bakar': 14000,
            'Ikan Goreng': 14000,
            'Telur Balado': 8000,
            'Sayur Singkong': 5000,
            'Gulai Nangka': 5000,
            'Sambal Terasi': 2000
        }
        self.minuman = {
            'Es Teh': 3000,
            'Es Jeruk': 4000,
            'Air Mineral': 2000
        }
        self.order = []
        self.drinks = []

    def show_menu(self):
        print("Menu Nasi Padang:")
        for item, price in self.menu.items():
            print(f"{item}: Rp {price}")
        print("Menu Minuman:")
        for item, price in self.minuman.items():
            print(f"{item}: Rp {price}")
        print("n")

    def add_to_order(self, item, category, porsi=1):
        if category == 'makanan':
            if item in self.menu:
                self.order.append((item, porsi))
            else:
                print("Menu tidak tersedia.")
        elif category == 'minuman':
            if item in self.minuman:
                self.drinks.append((item, porsi))
            else:
                print("Minuman tidak tersedia.")

    def calculate_total(self):
        total_makanan = sum(self.menu[item] * porsi for item, porsi in self.order)
        total_minuman = sum(self.minuman[item] * porsi for item, porsi in self.drinks)
        return total_makanan + total_minuman

    def apply_discount(self, total):
        discount = total * 0.10  # Diskon 10% untuk mahasiswa
        return total - discount

    def apply_package_discount(self, total):
        # Diskon paket menu tertentu, misalnya paket hemat
        package_discount = 5000
        return total - package_discount

    def print_receipt(self, nama_mahasiswa, total_before_discount, total_after_discount, total_after_package_discount):
        print(" Struk Pembelian ")
        print(f"Nama Mahasiswa: {nama_mahasiswa}")
        for item, porsi in self.order:
            print(f"{item} x{porsi}: Rp {self.menu[item] * porsi}")
        for item, porsi in self.drinks:
            print(f"{item} x{porsi}: Rp {self.minuman[item] * porsi}")
        print(f"Total sebelum diskon: Rp {total_before_discount}")
        print(f"Total setelah diskon 10%: Rp {total_after_discount}")
        print(f"Total setelah diskon paket: Rp {total_after_package_discount}")
    

def main():
    print("Selamat datang di Warung Nasi Padang!")
    nama_mahasiswa = input("Masukkan nama Anda: ")

    menu = NasiPadangMenu()
    while True:
        menu.show_menu()

        while True:
            pilihan_makanan = input("Masukkan nama lauk yang ingin ditambahkan (ketik 'selesai' jika sudah): ")
            if pilihan_makanan.lower() == 'selesai':
                break
            porsi_makanan = int(input("Masukkan jumlah porsi: "))
            menu.add_to_order(pilihan_makanan, 'makanan', porsi_makanan)

        while True:
            pilihan_minuman = input("Masukkan nama minuman yang ingin ditambahkan (ketik 'selesai' jika sudah): ")
            if pilihan_minuman.lower() == 'selesai':
                break
            porsi_minuman = int(input("Masukkan jumlah porsi: "))
            menu.add_to_order(pilihan_minuman, 'minuman', porsi_minuman)

        total_harga = menu.calculate_total()
        total_harga_setelah_diskon = menu.apply_discount(total_harga)
        total_harga_setelah_diskon_paket = menu.apply_package_discount(total_harga_setelah_diskon)

        menu.print_receipt(nama_mahasiswa, total_harga, total_harga_setelah_diskon, total_harga_setelah_diskon_paket)

        ulangi = input("Apakah Anda ingin memesan lagi? (ya/tidak): ")
        if ulangi.lower() == 'tidak':
            break
        else:
            menu.order.clear()
            menu.drinks.clear()

if __name__ == "__main__":
    main()

