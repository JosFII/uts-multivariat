import streamlit as st
import pandas as pd
st.markdown(
'''
<style>
    .stApp {
   background-color: white;
    }
 
       .stWrite,.stMarkdown,.stTextInput,h1, h2, h3, h4, h5, h6 {
            color: purple !important;
        }
</style>
''',
unsafe_allow_html=True
)
st.title("Analisis Preferensi Konsumen Produk Skincare")
st.markdown('dibuat oleh: Joseph F.H. (20234920002)')

st.header("Correspondence Analysis (CA)")
st.write("""Correspondence Analysis (CA), merupakan teknik reduksi dimensi yang digunakan untuk mempermudah melihat relasi pada data kategorik. CA mereduksi dimensi dari tabel kontigensi dan membuat hubungan antara variabel kategorik 
         lebih muda divisualisasikan dan diinterpertasikan.""")
st.write("""
Jadi tujuan dari Correspondence Analysis adalah membuat relasi pada data data kategorik lebih mudah dilihat dan dipahami
""")
st.write('''
         tiga langkah yang penting adalah
1. menginput data
2. preprosseing data         
3. melakuan CA dan menginterpertasikan hasilnya
''')

st.header('Implementasi di R')
st.markdown('''
Pertama, data harus dimasukan terlebih dahulu, akan digunakan dua tabel, tabel pertama yang digunakan adalah Tabel Kontingensi Tipe Produk vs Kelompok Usia
         
         table1 <- read_excel("table1.xlsx")
''')
st.write("berikut preview yang dari tabel pertama")
tab1=pd.read_excel('table1.xlsx')
tab1

st.markdown('''
selanjutnya tabel kedua merupakan tabel berisi Jumlah Kendaraan Bermotor Menurut Provinsi dan Jenis Kendaraan (unit) dari tahun 2022, 
data ini didapatkan dari website BPS pusat. 
            berikut linknya: https://www.bps.go.id/id/statistics-table/3/VjJ3NGRGa3dkRk5MTlU1bVNFOTVVbmQyVURSTVFUMDkjMyMwMDAw/jumlah-kendaraan-bermotor-menurut-provinsi-dan-jenis-kendaraan--unit-.html?year=2022

            table4= read.csv("Jumlah Kendaraan Bermotor Menurut Provinsi dan Jenis Kendaraan (unit), 2022.csv")
''')
st.write("berikut preview yang dari tabel kedua")
tab2=pd.read_csv("Jumlah Kendaraan Bermotor Menurut Provinsi dan Jenis Kendaraan (unit), 2022.csv")
tab2

st.subheader("CA pada tabel pertama")
st.write('''
sekarang akan dilakukan ca, pertama akan dilakukan ca pada tabel 1
''')

st.write('''
pertama harus dilhilangkan dulu kolom pertama dan merubahnya menjadi nama row, karena kolom tersebut merupakan variabel kategorik.
         
         table11=table1[c("muda (18-25)","dewasa(26-40)","Tua(>40)")]
         row.names(table11)=table1$...1
''')
st.write('''
terus untuk melakukan CA akan diperlukan library ca dan beberapa library lain
         
         library(FactoMineR)
        library(factoextra)
        library(ca)
''')
st.write('''
sekarang akan dilakukan dilakukan CA pda tabel pertama
         
         result1 = ca(table11)
''')

st.write('''
Setelah melakukan CA pada tabel pertama, akan dilihat nilai eigen dari hasil CA terlebih dahulu
         
         eig <- get_eigenvalue(result1)
    eig
         fviz_eig(result1)

''')
st.image("eigt1.png")
st.image('eig1.png')
st.write('''
Jadi chart dan tabel tersebut menunjukan seberapa banyak variance dari data yang dijelaskan setiap dimensi, 
jadi bisa dilihat bahwa dimensi pertama menjelaskan 97.8% dari variance data, dan dimenso kedua menjelaskan 2.2% dari variance data.
''')

st.write('''
Untuk melihat relasi antara kedua variabel kategorik dari tabel pertama, akan digunakan biplot dari hasil dari CA yang telah dilakukan.
         
         fviz_ca_biplot(result1) 
''')
st.image("bip.png")
st.markdown("""
Jadi dari biplot diatas kita dapat menginterpertasikan hasil biplot sebagai berikut,   
- cleanser paling sering dibeli oleh orang tua (40>), dan jarang dibeli oleh usia lain 
- serum paling sering dibeli oleh orang muda (18-25), dan jarang dibeli oleh usia lain 
- sun screen paling sering dibeli oleh orang dewasa (26-40) 
- moisterizer biasanya dibeli oleh orang muda (18-25) dan orang dewasa (26-40) 
""")

st.subheader("CA pada tabel kedua")
st.write('''
sekarang akan dilakukan CA pada tabel kedua
''')
st.write("""
pertama harus dilhilangkan dulu kolom pertama, yaitu kolom provinsi, dan kolom dan row total, terus  nama row menjadi isi kolom provinsi, karena kolom tersebut merupakan variabel kategorik.
         kolom dan row total dihilangkan karena akan menggangu hasil dari CA.

         tab41=table4[1:34,]
    tab42=tab41[2:5]
    row.names(tab42)=tab41$Provinsi
""")

st.write('''
Sekarang akan dilakukan CA pada tabel kedua
         
         result2 = ca(tab42)
''')

st.write('''
Selanjutnya akan dilihat niali eigenya dari hasil CA
         
         eig2 <- get_eigenvalue(result2)
    eig2
    fviz_eig(result2)
''')
st.image("eigt2.png")
st.image("eig2.png")
st.write('''
Jadi chart dan tabel tersebut menunjukan seberapa banyak variance dari data yang dijelaskan setiap dimensi, 
jadi bisa dilihat bahwa dimensi pertama menjelaskan 82.76% dari variance data, dan dimenso kedua menjelaskan 11.97% dari variance data dan dimensi ketiga menjelaskan 5.27% dari varians data.
''')


st.write('''
Untuk melihat relasi antara kedua variabel kategorik dari tabel kedua, akan digunakan biplot dari hasil dari CA yang telah dilakukan.
         
         fviz_ca_biplot(result2) 
''')

st.image("bip2.png")
st.write('''
Jadi dari biplot diatas kita dapat menginterpertasikan hasil biplot sebagai berikut,
- lebih banyak mobil ditemukan pada jawa barat, DKI jakarta, dan sulawesi tenggara.
- kendaraan bus dan truk paling banyak ditemukan sumatera selatan.
- sulawesi utara, dan DIY yogyakarta tidak berarah kepada kendaraan bermotor manapun
- kepulauan riau berada diantara mobil dan motor tapi jauh dari truk dan bus, jadi kepulauan riau memiliki banyak mobil dan motor, dan sedikit truk dan bus.
- sisa provinsi bearah kepada kendaraan motor, jadi dikebanyakn provinsi indonesia paling banyak ditemukan motor.
''')

st.header("kesimpulan")

st.subheader('hasil CA tabel 1')
st.write("""
berdasarkan hasil dari CA tabel satu didapatkan:
- cleanser paling sering dibeli orang tua (>40)
- serum paling sering dibeli oleh orang muda (18-25)
- sunscreen paling sering dibeli orang dewasa (26-39)
- moisterizer biasanya dibeli oleh orang muda (18-25) dan orang dewasa (26-39)
""")

st.subheader('hasil CA tabel 2')
st.write("""
berdasarkan hasil dari CA tabel dua didapatkan:
- Mobil paling banyak ditemukan di jawa barat, DKI jakarta, dan sulawesi tenggara.
- kendaraan bus dan truk paling banyak ditemukan sumatera selatan.
- sulawesi utara, dan DIY yogyakarta tidak berarah kepada kendaraan bermotor manapun
- kepulauan riau memiliki banyak mobil dan motor, dan sedikit truk dan bus.
- jadi dikebanyakn provinsi indonesia paling banyak ditemukan motor.
""")

st.subheader("rekomendasi strategi pemasaran")
st.write('''
- fokuskan setiap produk skincare kepada demografik utamanya
- jika suatu produk tidak memiliki demografik utama, pilih salah demografik yang sering membelinya dan jadikan demografik tersebut demografik utama.
- Jika ingin memperluas demografik suatu produk, buat produk baru yang fokus pada demografik yang diinginkan 

''')
