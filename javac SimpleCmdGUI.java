import java.util.Scanner;

public class SimpleCmdGUI {
    
    public static void clearScreen() {
        for (int i = 0; i < 50; i++) {
            System.out.println();
        }
    }
    
    public static void printBox(String title, String[] content) {
        int width = 60;
        
        // Top border
        System.out.print("+");
        for (int i = 0; i < width - 2; i++) System.out.print("-");
        System.out.println("+");
        
        // Title
        int titlePadding = (width - title.length() - 2) / 2;
        System.out.print("�");
        for (int i = 0; i < titlePadding; i++) System.out.print(" ");
        System.out.print(title);
        for (int i = 0; i < width - title.length() - titlePadding - 2; i++) System.out.print(" ");
        System.out.println("�");
        
        // Separator
        System.out.print("+");
        for (int i = 0; i < width - 2; i++) System.out.print("-");
        System.out.println("�");
        
        // Content
        for (String line : content) {
            System.out.print("� ");
            System.out.print(line);
            for (int i = 0; i < width - line.length() - 3; i++) System.out.print(" ");
            System.out.println("�");
        }
        
        // Bottom border
        System.out.print("+");
        for (int i = 0; i < width - 2; i++) System.out.print("-");
        System.out.println("+");
    }
    
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        boolean running = true;
        
        while (running) {
            clearScreen();
            
            // Header
            printBox("APLIKASI MANAJEMEN TOKO", new String[]{
                "Versi 1.0 | Copyright 2024"
            });
            
            System.out.println();
            
            // Menu
            printBox("MENU UTAMA", new String[]{
                "1. Data Barang",
                "2. Data Pelanggan",
                "3. Transaksi Penjualan",
                "4. Laporan",
                "5. Pengaturan",
                "6. Keluar"
            });
            
            System.out.print("\nPilih menu (1-6): ");
            String choice = scanner.nextLine();
            
            switch (choice) {
                case "1":
                    clearScreen();
                    printBox("DATA BARANG", new String[]{
                        "Kode  | Nama Barang       | Harga    | Stok",
                        "------|-------------------|----------|-----",
                        "B001  | Laptop ASUS       | 8,500,000| 10",
                        "B002  | Mouse Wireless    |   250,000| 25",
                        "B003  | Keyboard Mechanic |   750,000| 15",
                        "B004  | Monitor 24\"       | 2,500,000| 8"
                    });
                    System.out.print("\nTekan ENTER untuk kembali...");
                    scanner.nextLine();
                    break;
                    
                case "2":
                    clearScreen();
                    printBox("DATA PELANGGAN", new String[]{
                        "ID    | Nama Pelanggan    | Telepon       | Poin",
                        "------|-------------------|---------------|-----",
                        "C001  | PT. Abadi Jaya    | 021-1234567   | 1500",
                        "C002  | CV. Makmur Sentosa| 021-7654321   | 800",
                        "C003  | Toko Sinar Baru   | 021-8889999   | 1200",
                        "C004  | UD. Jaya Makmur   | 021-7776666   | 950"
                    });
                    System.out.print("\nTekan ENTER untuk kembali...");
                    scanner.nextLine();
                    break;
                    
                case "3":
                    clearScreen();
                    printBox("TRANSAKSI PENJUALAN", new String[]{
                        "Fitur transaksi penjualan",
                        "Masukkan kode barang: ______",
                        "Masukkan jumlah     : ______",
                        "",
                        "Tekan F1 untuk simpan",
                        "Tekan ESC untuk batal"
                    });
                    System.out.print("\nTekan ENTER untuk kembali...");
                    scanner.nextLine();
                    break;
                    
                case "6":
                    clearScreen();
                    printBox("KONFIRMASI KELUAR", new String[]{
                        "Apakah Anda yakin ingin keluar?",
                        "(Y) Ya, keluar aplikasi",
                        "(N) Tidak, kembali ke menu"
                    });
                    System.out.print("\nPilihan (Y/N): ");
                    String confirm = scanner.nextLine();
                    if (confirm.equalsIgnoreCase("Y")) {
                        running = false;
                    }
                    break;
                    
                default:
                    System.out.println("\nPilihan tidak valid!");
                    System.out.print("Tekan ENTER untuk melanjutkan...");
                    scanner.nextLine();
                    break;
            }
        }
        
        clearScreen();
        printBox("TERIMA KASIH", new String[]{
            "Terima kasih telah menggunakan aplikasi kami.",
            "Sampai jumpa kembali!"
        });
        
        scanner.close();
    }
}