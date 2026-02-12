import tkinter as tk
from tkinter import ttk
from rule_engine import Rule
from PIL import Image, ImageTk 
from pathlib import Path


# reguly ktore odpowiadaja wszystkim samochodom ponizej
rules = [
   {
        'condition': "budzet == '15000' and karoseria == 'Sedan' and silnik == 'Diesel'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Audi 80 B4 1.9tdi 1994 8000zł', 'opis': 'Audi 80 B4 1.9 TDI to solidny wybór dla kierowców ceniących sobie komfort, oszczędność paliwa oraz niezawodność. Jego klasyczny wygląd i dobre osiągi sprawiają, że jest to auto, które nadal przyciąga uwagę na drogach. Idealny dla osób szukających pojazdu do codziennego użytku lub projektu. Coraz częstszy widok na klasycznych zlotach motoryzacyjnych','zdjecie': '15_audi_80_sedan.jpg'}
    },
    {
        'condition': "budzet == '15000' and karoseria == 'Sedan' and silnik == 'Benzyna'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Ford Mondeo mk3 2005 2.0 5000zł', 'opis': ' Mondeo mk3 jest napędzane silnikiem benzynowym o pojemności 2.0 litra, który oferuje zrównoważoną moc oraz dobrą dynamikę jazdy. Silnik ten charakteryzuje się płynnością pracy oraz wystarczającą mocą do komfortowego pokonywania zarówno tras szybkiego ruchu, jak i miejskich ulic.','zdjecie': '15_mondeo_mk3_sedan.jfif'}
    },
    {
        'condition': "budzet == '15000' and karoseria == 'Sedan' and silnik == 'LPG'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'BMW E39 2.0 LPG 1996 11000zł', 'opis': 'BMW E39 2.0 LPG z 1996 roku to elegancki sedan, który łączy w sobie sportowy charakter z komfortem jazdy, oferując niezawodny silnik na gaz płynny, przestronność wnętrza oraz atrakcyjny design, co czyni go idealnym wyborem dla osób ceniących sobie zarówno styl, jak i oszczędność paliwa.','zdjecie': '15_bmw_e39_sedan.jfif'}
    },
        {
        'condition': "budzet == '15000' and karoseria == 'Kombi' and silnik == 'Diesel'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Volkswagen Passat B5 FL 2004 1.9tdi 8500zł', 'opis': 'Volkswagen Passat B5 FL z 2004 roku, napędzany silnikiem 1.9 TDI, to elegancki i przestronny samochód, który łączy w sobie oszczędność paliwa z komfortem jazdy, czyniąc go idealnym wyborem dla rodzin oraz osób często podróżujących.','zdjecie': '15_passat_kombi.jpeg'}
    },
    {
        'condition': "budzet == '15000' and karoseria == 'Kombi' and silnik == 'Benzyna'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'AUDI A4 B6 2002 1.8t 12000zł', 'opis': 'AUDI A4 B6 z 2002 roku, wyposażone w silnik 1.8t, to luksusowy avant, który oferuje doskonałą dynamikę jazdy oraz wyspecjalizowane detale wykończenia, zapewniając jednocześnie wygodę i styl na najwyższym poziomie.','zdjecie': '15_audi_a6_kombi.jfif'}
    },
    {
        'condition': "budzet == '15000' and karoseria == 'Kombi' and silnik == 'LPG'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Honda Accord 2004 2.0 LPG 12500zł', 'opis': 'Honda Accord z 2004 roku z silnikiem 2.0 LPG to niezawodne kombi, który łączy w sobie przestronność wnętrza z efektywnością paliwową, co czyni go doskonałym wyborem dla osób ceniących komfort i ekonomię.','zdjecie': '15_Honda_Accord_kombi.jfif'}
    },
        {
        'condition': "budzet == '15000' and karoseria == 'Cabrio' and silnik == 'Diesel'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Volvo c70 2.4d 2002 14900zł', 'opis': 'Volvo C70 z 2002 roku, napędzane silnikiem 2.4d, to elegancki kabriolet, który oferuje połączenie sportowego charakteru z luksusowym wykończeniem, idealny dla tych, którzy pragną cieszyć się jazdą w otwartym powietrzu.','zdjecie': '15_volvo_c70_cabrio.jfif'}
    },
    {
        'condition': "budzet == '15000' and karoseria == 'Cabrio' and silnik == 'Benzyna'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Opel Astra Bertone Cabrio 1.8 2001 14000zł', 'opis': 'Opel Astra Bertone Cabrio z 2001 roku, wyposażony w silnik 1.8, to stylowy kabriolet, który zachwyca nie tylko swoim wyglądem, ale także dynamicznymi osiągami i komfortem jazdy w słoneczne dni.','zdjecie': '15_bertone_cabrio.jfif'}
    },
    {
        'condition': "budzet == '15000' and karoseria == 'Cabrio' and silnik == 'LPG'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Renault Megane 2.0 LPG 2006 14500zł', 'opis': 'Renault Megane z 2006 roku z silnikiem 2.0 LPG to nowoczesne cabrio, który oferuje wszechstronność i oszczędność paliwa, idealny dla osób szukających praktycznego auta do codziennych dojazdów.','zdjecie': '15_megane_cabrio.jfif'}
    },
        {
        'condition': "budzet == '15000' and karoseria == 'Coupe' and silnik == 'Diesel'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'BMW e46 2002 2.0d 13500zł', 'opis': 'BMW E46 z 2002 roku z silnikiem 2.0d to sportowe coupe o dynamicznych osiągach i precyzyjnym prowadzeniu, który zachwyca zarówno entuzjastów motoryzacji, jak i osoby ceniące komfort podróży.','zdjecie': '15_e46_coupe.jpeg'}
    },
    {
        'condition': "budzet == '15000' and karoseria == 'Coupe' and silnik == 'Benzyna'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Hyundai Coupe 1.8 2002 8000zł', 'opis': 'Hyundai Coupe z 2002 roku napędzane silnikiem 1.8 to kompaktowy samochód sportowy o atrakcyjnym designie i zwrotności, który przyciąga uwagę młodszych kierowców szukających emocji na drodze.','zdjecie': '15_hyundai_coupe.jfif'}
    },
    {
        'condition': "budzet == '15000' and karoseria == 'Coupe' and silnik == 'LPG'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Mercedes CLK 320 3.2 1999 13000zł', 'opis': 'Mercedes CLK 320 z 1999 roku wyposażony w silnik 3.2 to luksusowy coupe o eleganckiej sylwetce i doskonałych osiągach, oferujący komfort podróży na najwyższym poziomie oraz prestiż marki.','zdjecie': '15_clk_coupe.jfif'}
    },
        {
        'condition': "budzet == '15000' and karoseria == 'SUV' and silnik == 'Diesel'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Hyundai Tucson 2006 2.0d 10900zł', 'opis': 'Hyundai Tucson z 2006 roku napędzany silnikiem 2.0d to wszechstronny SUV, który zapewnia przestronność wnętrza oraz solidne osiągi zarówno w mieście, jak i w terenie.','zdjecie': '15_tucson_suv.jpg'}
    },
    {
        'condition': "budzet == '15000' and karoseria == 'SUV' and silnik == 'Benzyna'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Toyota RAV4 2.0 2003 12500zł', 'opis': 'Toyota RAV4 z 2003 roku z silnikiem 2.0 to niezawodny SUV o dużej przestrzeni bagażowej i wysokim komforcie jazdy, idealny dla rodzin oraz osób aktywnych.','zdjecie': '15_rav4_suv.JPG'}
    },
    {
        'condition': "budzet == '15000' and karoseria == 'SUV' and silnik == 'LPG'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Kia Sportage 4WD 2006 2.0 LPG 9000zł', 'opis': 'Kia Sportage 4WD z 2006 roku napędzana silnikiem 2.0 LPG to praktyczny SUV z napędem na cztery koła, który oferuje wszechstronność oraz ekonomię paliwa w atrakcyjnej cenie.','zdjecie': '15_kia_suv.jpg'}
    },
    
    #### powyzej do 15k
    
        {
        'condition': "budzet == '30000' and karoseria == 'Sedan' and silnik == 'Diesel'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Jaguar XJ 3.0d 2011 29900zł', 'opis': 'Jaguar XJ z 2011 roku napędzany silnikiem 3.0d to luksusowy sedan o niepowtarzalnym stylu i doskonałych osiągach, który zapewnia wyjątkowe doświadczenia podczas każdej podróży.','zdjecie': '1530_jaguar_xj_sedan.jpg'}
    },
    {
        'condition': "budzet == '30000' and karoseria == 'Sedan' and silnik == 'Benzyna'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Toyota Camry 2.4 2007 26900zł', 'opis': 'Toyota Camry z 2007 roku wyposażona w silnik 2.4 to elegancki sedan o przestronnym wnętrzu i wysokim komforcie jazdy, idealny dla tych szukających niezawodności i klasy.','zdjecie': '1530_camry_sedan.jpg'}
    },
    {
        'condition': "budzet == '30000' and karoseria == 'Sedan' and silnik == 'LPG'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Citroen C5 2008 1.6+LPG 27000zł', 'opis': 'Citroen C5 z 2008 roku, napędzany silnikiem 1.6 LPG, to komfortowy sedan, który łączy elegancki design z oszczędnością paliwa, oferując przestronne wnętrze oraz nowoczesne technologie, idealny dla osób szukających stylowego i praktycznego pojazdu.','zdjecie': '1530_c5_sedan.jpg'}
    },
        {
        'condition': "budzet == '30000' and karoseria == 'Kombi' and silnik == 'Diesel'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Ford Focus 1.6TDCI 2011 17000zł', 'opis': 'Ford Focus z 2011 roku wyposażony w silnik 1.6 TDCI to praktyczne kombi o nowoczesnym designie, który zapewnia komfortową jazdę zarówno w mieście, jak i na trasie.','zdjecie': '1530_focus_kombi.jpg'}
    },
    {
        'condition': "budzet == '30000' and karoseria == 'Kombi' and silnik == 'Benzyna'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Renault Megane 1.6 2012 22900zł', 'opis': 'Renault Megane z 2012 roku napędzany silnikiem 1.6 to stylowe kombi o nowoczesnych liniach nadwozia oraz ekonomicznym zużyciu paliwa, idealny do codziennych dojazdów.','zdjecie': '1530_megane_kombi.jpg'}
    },
    {
        'condition': "budzet == '30000' and karoseria == 'Kombi' and silnik == 'LPG'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Mazda 6 2.0+LPG 2009 23000zł', 'opis': 'Mazda 6 z instalacją LPG z 2009 roku to eleganckie kombi o sportowym charakterze i przestronnym wnętrzu, który oferuje przyjemność z jazdy przy jednoczesnej oszczędności paliwa.','zdjecie': '1530_mazda6_kombi.jfif'}
    },
        {
        'condition': "budzet == '30000' and karoseria == 'Cabrio' and silnik == 'Diesel'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Volkswagen Eos 2.0tdi 2008 24900zł', 'opis': 'Volkswagen Eos z 2008 roku napędzany silnikiem 2.0 TDI to kabriolet o eleganckim wyglądzie i dynamicznych osiągach, idealny do letnich przejażdżek przy otwartym dachu.','zdjecie': '1530_eos_cabrio.jpg'}
    },
    {
        'condition': "budzet == '30000' and karoseria == 'Cabrio' and silnik == 'Benzyna'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Mazda MX5 1.6 2004 22000zł', 'opis': 'Mazda MX-5 z 2004 roku wyposażona w silnik 1.6 to kultowy roadster o lekkiej konstrukcji i znakomitych właściwościach jezdnych, który dostarcza niezapomnianych emocji podczas każdej jazdy.','zdjecie': '1530_mx5_cabrio].jpg'}
    },
    {
        'condition': "budzet == '30000' and karoseria == 'Cabrio' and silnik == 'LPG'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Peugeot 307cc 1.6+LPG 2011 20000zł', 'opis': 'Peugeot 307cc z instalacją LPG z 2011 roku to stylowy kabriolet oferujący połączenie komfortu i oszczędności paliwa w atrakcyjnym opakowaniu dla miłośników jazdy w otwartym powietrzu.','zdjecie': '1530_307cc_cabrio.jpg'}
    },
        {
        'condition': "budzet == '30000' and karoseria == 'Coupe' and silnik == 'Diesel'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Renault Laguna Coupe 2.0d 2009 18000zł', 'opis': 'Renault Laguna Coupe z silnikiem 2.0d z 2009 roku to elegancki coupe o nowoczesnym designie oraz dynamicznych osiągach, które przyciąga wzrok na drodze.','zdjecie': '1530_laguna_coupe.jpg'}
    },
    {
        'condition': "budzet == '30000' and karoseria == 'Coupe' and silnik == 'Benzyna'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Fiat Coupe 2.0 Turbo 16V 1993 20000zł', 'opis': 'Fiat Coupe Turbo z lat dziewięćdziesiątych (1993) to klasyczny sportowy model o mocnym silniku Turbo oraz niepowtarzalnym stylu retro, który cieszy się uznaniem kolekcjonerów.','zdjecie': '1530_fiat_coupe.jpg'}
    },
    {
        'condition': "budzet == '30000' and karoseria == 'Coupe' and silnik == 'LPG'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Alfa Romeo GT 3.2 V6 +LPG 2005 20000zł', 'opis': 'Alfa Romeo GT V6 + LPG z 2005 roku to sportowe coupe charakteryzujące się włoskim stylem oraz mocnym silnikiem V6, które dostarcza emocji podczas każdej jazdy.','zdjecie': '1530_alfa_coupe.jpg'}
    },
        {
        'condition': "budzet == '30000' and karoseria == 'SUV' and silnik == 'Diesel'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Nissan Quashkai 2.0d 2007 4x4 24500zł', 'opis': 'Nissan Qashqai z napędem na cztery koła (4x4) i silnikiem diesla (2007) to wszechstronny SUV oferujący przestronność oraz komfort podróży zarówno w mieście jak i poza nim.','zdjecie': '1530_nissan_suv.jpg'}
    },
    {
        'condition': "budzet == '30000' and karoseria == 'SUV' and silnik == 'Benzyna'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Mazda CX-7 2.3t 2007 24000zł', 'opis': 'Mazda CX-7 z turbosprężarką (2007) to sportowy SUV o dynamicznych osiągach oraz nowoczesnym designie, idealny dla osób ceniących sobie zarówno styl jak i funkcjonalność.','zdjecie': '1530_cx7_suv.jpg'}
    },
    {
        'condition': "budzet == '30000' and karoseria == 'SUV' and silnik == 'LPG'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Dacia Sandero 0.9+LPG 2016 28000zł', 'opis': 'Dacia Sandero z instalacją LPG (2016) to praktyczny hatchback o niskich kosztach eksploatacji oraz przestronnym wnętrzu idealnym dla rodzin szukających ekonomicznego auta.','zdjecie': '1530_sandero_suv.jpg'}
    },
    
    #### powyzej do 30k
        
        {
        'condition': "budzet == '30000+' and karoseria == 'Sedan' and silnik == 'Diesel'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Peugeot 508 2.2d 2014 40000zł', 'opis': 'Peugeot 508 (2014) napędzany mocnym silnikiem diesla (2.2d) to elegancki sedan klasy średniej oferujący wysoki komfort jazdy oraz nowoczesne technologie wspierające kierowcę.','zdjecie': '30_peugeot_sedan.jpg'}
    },
    {
        'condition': "budzet == '30000+' and karoseria == 'Sedan' and silnik == 'Benzyna'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Mercedes S500L 5.5 2007 49000zł', 'opis': 'Mercedes S500L (2007) wyposażony w potężny silnik V8 (5.5) to luksusowa limuzyna oferująca najwyższy poziom komfortu oraz prestiżu dla wymagających kierowców.','zdjecie': '30_S500L_sedan.jpg'}
    },
    {
        'condition': "budzet == '30000+' and karoseria == 'Sedan' and silnik == 'LPG'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Fiat Tipo 1.4 + LPG 2020 35000zł', 'opis': 'Fiat Tipo (2020) z instalacją LPG (1.4) to nowoczesny hatchback charakteryzujący się praktycznością oraz niskimi kosztami eksploatacji w przystępnej cenie.','zdjecie': '30_tipo_sedan.jpg'}
    },
        {
        'condition': "budzet == '30000+' and karoseria == 'Kombi' and silnik == 'Diesel'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Audi A6 C6 3.0TDI 2010 40000zł', 'opis': 'Audi A6 C6 (2010) napędzane potężnym silnikiem diesla (3.0 TDI) to luksusowy avant oferujący doskonałe osiągi oraz wysoki standard wykończenia wnętrza dla wymagających kierowców.','zdjecie': '30_a6_kombi.jpg'}
    },
    {
        'condition': "budzet == '30000+' and karoseria == 'Kombi' and silnik == 'Benzyna'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Skoda Octavia 2.0 2013 35500zł', 'opis': 'Skoda Octavia (2013) wyposażona w mocny silnik benzynowy (2.0) to praktyczne kommbi o dużej przestrzeni bagażowej oraz nowoczesnych rozwiązaniach technologicznych dla rodzin.','zdjecie': '30_octavia_kombi.jpg'}
    },
    {
        'condition': "budzet == '30000+' and karoseria == 'Kombi' and silnik == 'LPG'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Kia Ceed 1.6+LPG 2015 42000zł', 'opis': 'Kia Ceed (2015) ze sprężonym gazem LPG (1.6) to wszechstronne kombi charakteryzujący się niskim zużyciem paliwa oraz wysokim poziomem komfortu podczas codziennych dojazdów.','zdjecie': '30_ceed_kombi.jpg'}
    },
        {
        'condition': "budzet == '30000+' and karoseria == 'Cabrio' and silnik == 'Diesel'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Audi A3 2.0 2016 40000zł', 'opis': 'Audi A3 (2016) napędzane mocnym silnikiem benzynowym (2.0) to kompaktowe cabrio oferujące sportowe osiągi oraz elegancki design idealny do miejskich warunków.','zdjecie': '30_a3_cabrio.jpg'}
    },
    {
        'condition': "budzet == '30000+' and karoseria == 'Cabrio' and silnik == 'Benzyna'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'BMW Seria 6 645 Ci 4.5 2005 35000zł', 'opis': 'BMW Seria 6 (645 Ci) z potężnym silnikiem V8 (4.5) to ładne cabrio o niepowtarzalnym stylu i doskonałych osiągach na drodze dla miłośników motoryzacji.','zdjecie': '30_seria6_cabrio.jpg'}
    },
    {
        'condition': "budzet == '30000+' and karoseria == 'Cabrio' and silnik == 'LPG'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Toyota MR2 1.8+LPG 2000 35000zł', 'opis': 'Toyota MR2 (2000) ze sprężonym gazem LPG (1.8) to kompaktowy roadster charakteryzujący się lekkością konstrukcji oraz sportowym charakterze dostarczającym niezapomnianych emocji za kierownicą.','zdjecie': '30_mr2_cabrio.jpg'}
    },
        {
        'condition': "budzet == '30000+' and karoseria == 'Coupe' and silnik == 'Diesel'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'BMW Seria 1 120 2.0d 2011 42500zł', 'opis': 'BMW Seria 1 (120 d) z lat dwutysięcznych (2011) napędzane mocnym dieslem (2.0d) oferuje sportowe osiągi oraz zwrotność w miejskich warunkach przy zachowaniu wysokiego komfortu podróży.','zdjecie': '30_seria1_coupe.jpg'}
    },
    {
        'condition': "budzet == '30000+' and karoseria == 'Coupe' and silnik == 'Benzyna'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Hyundai Veloster 1.6 2013 35000zł', 'opis': 'Hyundai Veloster (2013) wyposażony w dynamiczny silnik benzynowy (1.6) to oryginalne coupe o nietypowym designie i sportowych osiągach idealny dla młodych kierowców szukających emocji na drodze.','zdjecie': '30_veloster_coupe.jpg'}
    },
    {
        'condition': "budzet == '30000+' and karoseria == 'Coupe' and silnik == 'LPG'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Volkswagen Beetle 1.6+LPG 2014 42000zł', 'opis': 'Volkswagen Beetle (2014) ze sprężonym gazem LPG (1.6) to kultowy model w nowoczesnej odsłonie oferujący unikalny styl oraz oszczędność paliwa przy jednoczesnej przyjemności prowadzenia.','zdjecie':'30_beetle_coupe.jfif'}
    },
        {
        'condition': "budzet == '30000+' and karoseria == 'SUV' and silnik == 'Diesel'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Ford Kuga mk2 2.0d 2014 44900zł', 'opis': 'Ford Kuga mk2 (2014) napędzany mocnym dieslem (2.0d) to wszechstronny SUV oferujący przestronność wnętrza oraz zaawansowane systemy bezpieczeństwa dla rodzin poszukujących komfortu podróży.','zdjecie':'30_kuga_suv.jfif'}
    },
    {
        'condition': "budzet == '30000+' and karoseria == 'SUV' and silnik == 'Benzyna'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'BMW X1 2014 2.0 45000zł', 'opis': 'BMW X1 (2014) ze sprężonym gazem LPG (2.0) to kompaktowy SUV charakteryzujący się dynamicznymi osiągami oraz wysokim poziomem komfortu zarówno w mieście jak i na dłuższych trasach.','zdjecie':'30_x1_suv.jpg'}
    },
    {
        'condition': "budzet == '30000+' and karoseria == 'SUV' and silnik == 'LPG'",
        'action': lambda fact: {'ktora': fact.get('ktora', ''), 'wynik': 'Audi Q5 2010 2.0+LPG 40000zł', 'opis': 'Audi Q5 (2010) wyposażone w instalację LPG (2.0) to elegancki SUV oferujący połączenie luksusu i funkcjonalności idealne dla osób poszukujących przestronnego pojazdu do codziennych dojazdów.','zdjecie':'30_q5_SUV.jpg'}
    }
    
]

def find_car():
    fact = {
        'budzet': budget_var.get(),
        'karoseria': body_var.get(),
        'silnik': engine_var.get(),
    }
    for rule in rules:
        try:
            engine = Rule(rule['condition'])
            if engine.matches(fact):
                result = rule['action'](fact)
                result_label.config(text=f"{result['wynik']}\n{result['opis']}")
                load_image(result['zdjecie'])
                return
        except Exception as e:
            result_label.config(text=f"Błąd: {e}")
    if budget_var.get() or body_var.get() or engine_var.get() == '':
        result_label.config(text="Nie wybrano żadnego auta. Wybierz interesujące Cię parametry i spróbuj ponownie")
        return


    
def clear():
    budget_var.set('')  
    body_var.set('')  
    engine_var.set('') 
    result_label.config(text='') 
    image_label.config(image='')
    
def load_image(image_path):
    try:
        img = Image.open(image_path)
        img = img.resize((400, 250))  # Zmiana rozmiaru obrazu
        photo = ImageTk.PhotoImage(img)
        
        # Wyświetlenie obrazu w etykiecie
        image_label.config(image=photo)
        image_label.image = photo  # Zachowaj referencję do obrazu
    except Exception as e:
        image_label.config(text=f"Błąd ładowania obrazu: {e}") 
    
    
# Inicjalizacja GUI

root = tk.Tk()
root.title("System ekspercki wspomagający wybór auta")
root.geometry("1024x768")

# Load image
background_image = Image.open("background.png")  # Replace "background.png" with your image file path
background_image = background_image.resize((1024, 768), Image.LANCZOS)
bg_image = ImageTk.PhotoImage(background_image)

# Background label
bg_label = tk.Label(root, image=bg_image)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# Set style
style = ttk.Style()
style.configure("TButton", 
                font=("Helvetica", 12), 
                padding=10, 
                background="#f69d97", 
                foreground="black")
style.map("TButton", background=[('active', '#f69d97'), ('disabled', '#f69d97')])

style.configure("TLabel", 
                font=("Helvetica", 12), 
                background="#f69d97", 
                foreground="black")

style.configure("TCombobox", 
                font=("Helvetica", 12), 
                foreground="#333333", 
                background="#ffffff",
                fieldbackground="#ffffff")

# Selection fields
ttk.Label(root, text="Określ swój maksymalny budżet").pack(pady=10)
budget_var = tk.StringVar()
ttk.Combobox(root, textvariable=budget_var, values=["15000", "30000", "30000+"]).pack(pady=5)

ttk.Label(root, text="Jaki typ karoserii preferujesz?").pack(pady=10)
body_var = tk.StringVar()
ttk.Combobox(root, textvariable=body_var, values=["Sedan", "Kombi", "Cabrio", "Coupe", "SUV"]).pack(pady=5)

ttk.Label(root, text="Jaki rodzaj paliwa Cię interesuje?").pack(pady=10)
engine_var = tk.StringVar()
ttk.Combobox(root, textvariable=engine_var, values=["Diesel", "Benzyna", "LPG"]).pack(pady=5)

# Search button
ttk.Button(root, text="Znajdź samochód", command=find_car).pack(pady=20)

ttk.Button(root, text="Wyczyść pole wyszukiwania", command=clear).pack(pady=10)

# Result field
result_label = tk.Label(root,text='', wraplength=400, justify="center", font=("Helvetica", 12), bg="#f69d97", fg="black")
result_label.pack(pady=20)

# Image label
image_label = tk.Label(root, bg="#f69d97")
image_label.pack(pady=10)

# Start the application
root.mainloop()
