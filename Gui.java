import java.util.Scanner;

public class GUI {
    
    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        
        while(true) {
            // Clear screen
            System.out.print("\033[H\033[2J");
            System.out.flush();
            
            // Tampilan GUI
            System.out.println("+------------------------------+");
            System.out.println("¦         MENU UTAMA           ¦");
            System.out.println("¦------------------------------¦");
            System.out.println("¦  1. Lihat Data               ¦");
            System.out.println("¦  2. Tambah Data              ¦");
            System.out.println("¦  3. Hapus Data               ¦");
            System.out.println("¦  4. Keluar                   ¦");
            System.out.println("+------------------------------+");
            System.out.print("Pilihan: ");
            
            String pilihan = input.nextLine();
            
            if(pilihan.equals("1")) {
                System.out.println("\nData 1: Andi");
                System.out.println("Data 2: Budi");
                System.out.println("Data 3: Citra");
                System.out.print("\nTekan ENTER...");
                input.nextLine();
            }
            else if(pilihan.equals("2")) {
                System.out.print("Nama: ");
                String nama = input.nextLine();
                System.out.println("Data " + nama + " berhasil ditambah!");
                System.out.print("Tekan ENTER...");
                input.nextLine();
            }
            else if(pilihan.equals("4")) {
                System.out.println("\nTerima kasih!");
                break;
            }
        }
        input.close();
    }
}