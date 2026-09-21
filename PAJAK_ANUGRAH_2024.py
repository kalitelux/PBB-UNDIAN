import flet as ft
import random
import pandas as pd
import threading
import time
import mysql.connector

mydb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "",
    database = "bapenda"
)

running = False

def fetch_data():
        conn = mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "",
            database = "bapenda"
        )
        
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM undian")
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows

def data_table_page():
    data = fetch_data()

    # Define columns for DataTable
    columns = [
        ft.DataColumn(ft.Text("No Urut")),
        ft.DataColumn(ft.Text("NOP")),
        ft.DataColumn(ft.Text("Subjek")),
        # Add more columns as needed
    ]

    # Create rows for DataTable
    rows = []
    for row in data:
        cells = [ft.DataCell(ft.Text(str(cell))) for cell in row]
        rows.append(ft.DataRow(cells=cells))
        print(cells)

    # Create DataTable with fetched data
    data_table = ft.DataTable(columns=columns, rows=rows, expand=True)

    # Return the data table as a view
    return data_table

def main(page: ft.Page):
    page.title = "Undian PBB"
    page.window_full_screen = True

    page.vertical_alignment = ft.MainAxisAlignment.START
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    # page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    global hasil_NOP_text
    global hasil_NAMA_text
    global running
    # peserta = ['Andi', 'Budi', 'Citra', 'Dedi', 'Eka', 'Fani', 'Gita', 'Hadi', 'Indra', 'Joko']
    data = {
            'NIK' : [],
            'NOP' : []
            }
    # peserta = pd.DataFrame(data)
    peserta = pd.read_csv("nop_terpatuhku.csv")

    
    def on_select(e):
        selected_index = e.control.selected_index
        if selected_index == 0:
            show_home()
        elif selected_index == 1:
            show_profile()
        elif selected_index == 2:
            show_pemenang()
            # data_table_page()
            

    def show_home():
        page.controls.clear()
        form = ft.Column([
            ft.Container(
                ft.Text("PAJAK ANUGRAH KE 3", size=40, color=ft.colors.WHITE, bgcolor=ft.colors.BLUE_600, weight=ft.FontWeight.BOLD),
                alignment=ft.alignment.center,
            ),
            ft.Container(
                ft.Text("BADAN PENDAPATAN DAERAH (BAPENDA)", size=40, color=ft.colors.WHITE, bgcolor=ft.colors.BLUE_600, weight=ft.FontWeight.BOLD),
                alignment=ft.alignment.center,
            ),
            ft.Container(
                ft.Image(src=f"logo_serang.png", width=300, height=300, fit=ft.ImageFit.CONTAIN),
                alignment=ft.alignment.center,
            ),
            ft.Container(
                ft.Text("KABUPATEN SERANG", size=40, color=ft.colors.WHITE, bgcolor=ft.colors.BLUE_600, weight=ft.FontWeight.BOLD),
                alignment=ft.alignment.center,
            ),
        ], alignment=ft.MainAxisAlignment.CENTER)
        page.controls.append(form)
        page.update()

    # Fungsi animasi untuk memilih pemenang secara acak
    def animate():
        global running
        while running:
            if data:
                pemenang = random.randint(0, len(peserta) - 1)
                random_data = peserta.iloc[pemenang]
                hasil_NOP_text.value = f"{random_data['NOP']}"
                hasil_NAMA_text.value = f"{random_data['NM_WP']}"
                page.update()
            time.sleep(0.1)

    # Fungsi untuk memulai animasi
    def start_animation(e):
        global running
        running = True
        threading.Thread(target=animate).start()

    # Fungsi untuk menghentikan animasi dan menampilkan pemenang
    def stop_animation(e):
        global running
        running = False
        if data:
            pemenang = random.randint(0, len(peserta) - 1)
            random_data = peserta.iloc[pemenang]
            hasil_NOP_text.value = f"{random_data['NOP']}"
            hasil_NAMA_text.value = f"{random_data['NM_WP']}"
            job1 = mydb.cursor()
            query = "INSERT INTO undian (nop, nama, keterangan) VALUES (%s, %s, %s)"
            pemenang = (random_data['NOP'], random_data['NM_WP'], "juara")
            print(random_data['NOP'], random_data['NM_WP'])
            job1.execute(query, pemenang)
            mydb.commit()
        else:
            hasil_NOP_text.value = "Tidak ada peserta dalam undian."
        page.update()
    
    # Fungsi untuk mengatur ulang daftar peserta
    def reset_peserta(e):
        job2 = mydb.cursor()
        query1 = "DELETE FROM undian"
        query2 = "ALTER TABLE undian AUTO_INCREMENT = 1"
        # pemenang = (random_data['NOP'], random_data['NAMA'], "juara")
        job2.execute(query1)
        job3 = mydb.cursor()
        job3.execute(query2)
        mydb.commit()
        hasil_NOP_text.value = "Data berhasil dihapus"
        hasil_NAMA_text.value = "Subjek"
        page.update()

    def show_profile():
        page.controls.clear()
        form = ft.Column([
            ft.Container(
                ft.Image(src=f"logo_serang.png", width=200, height=200, fit=ft.ImageFit.CONTAIN),
                alignment=ft.alignment.center,
            ),
            ft.Container(
                ft.Text("NOMOR OBJEK PAJAK", size=20, weight=ft.FontWeight.BOLD),
                alignment=ft.alignment.center,
            ),
            ft.Container(
                # hasil_text, size=20
                hasil_NOP_text, alignment=ft.alignment.center
                # ft.Row(hasil_text), alignment=ft.alignment.center,
            ),
            ft.Container(
                # hasil_text, size=20
                hasil_NAMA_text, alignment=ft.alignment.center
                # ft.Row(hasil_text), alignment=ft.alignment.center,
            ),
            ft.Container(
                ft.Text("   ", size=20, weight=ft.FontWeight.BOLD),
                alignment=ft.alignment.center,
            ),            
            ft.Container(
               ft.Row([
                    ft.ElevatedButton(text="Start", on_click=start_animation),
                    ft.ElevatedButton(text="Stop", on_click=stop_animation),
                    ft.ElevatedButton(text="Reset", on_click=reset_peserta),
                    # hasil_text
                ], alignment=ft.MainAxisAlignment.CENTER)
            ),
            
        ], alignment=ft.MainAxisAlignment.CENTER)
        page.controls.append(form)
        page.update()

    def show_pemenang():
        page.controls.clear()
        # data_list = fetch_data()
        # print(data_list)
        pemenang_tbl = ft.Column([
            # data_table_page()
            ft.Container(
                ft.Image(src=f"logo_serang.png", width=150, height=150, fit=ft.ImageFit.CONTAIN),
                alignment=ft.alignment.center,
            ),
            ft.Container(
                ft.Text("List Pemenang Pajak Anugrah", size=20, weight=ft.FontWeight.BOLD),
                alignment=ft.alignment.center,
            ),
            ft.Container(
               data_table_page(), alignment=ft.alignment.center,
            ),
            
        ])
        page.controls.append(pemenang_tbl)
        page.update()

    nav_bar = ft.NavigationBar(
        destinations=[
            ft.NavigationDestination(icon=ft.icons.HOME, label="Home"),
            ft.NavigationDestination(icon=ft.icons.SETTINGS, label="Undian"),
            ft.NavigationDestination(icon=ft.icons.PERSON, label="Pemenang"),
        ],
        on_change=on_select,
    )

    ap_bar = ft.AppBar(
        leading = ft.TextButton("XT", style=ft.ButtonStyle(padding=0)),
        title = ft.Text("KALI-TELUX"), 
        actions= [
            ft.IconButton(ft.cupertino_icons.ADD, style=ft.ButtonStyle(padding=0))
        ],
        bgcolor=ft.colors.with_opacity(0.4, ft.cupertino_colors.SYSTEM_BACKGROUND)
    )

    page.navigation_bar = nav_bar
    page.appbar = ap_bar
    hasil_NOP_text = ft.Text("xx.xx.xxx.xxx.xxx.xxxx.x", size=40, weight=ft.FontWeight.BOLD)
    hasil_NAMA_text = ft.Text("xxxxxx", size=40, weight=ft.FontWeight.BOLD)

    show_home()
    page.update()

ft.app(target=main)
