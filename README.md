# Szkript nyelvek Python – Projektfeladat

## Hallgató
**Név:** Kozma Márk  
**Kurzus:** Szkript nyelvek Python  
**NK kód:** ABNKPV  

---

## Feladat rövid leírása

A projekt egy grafikus felületű **Edzésnapló alkalmazás**, amelyben a felhasználó  
különféle gyakorlatokat adhat hozzá (pl. fekvőtámasz, guggolás), megadhatja:

- a gyakorlat nevét,
- a mennyiséget,
- az egységet (perc vagy ismétlés),
- az intenzitást.

A program kiszámítja az adott gyakorlat becsült kalóriaértékét,  
hozzáadja az összesített kalóriaértékhez,  
megjeleníti a listában, és **fájlba is elmenti** (`edzesnaplo.txt`).

A felhasználó kérhet **véletlenszerű edzésötletet** is.  
A program teljes egészében grafikus, eseményvezérelt, saját modulokkal és saját osztállyal.

---

## Modulok és függvények

### 🔹 1. Standard, tanult modulok

#### `tkinter`, `tkinter.ttk`, `tkinter.messagebox`
- Ablak létrehozása
- Beviteli mezők, gombok, listbox
- Üzenetek megjelenítése
- Eseménykezelés (`command=`, `bind`)

#### `random`
- `random.choice()` – véletlen gyakorlat/intenzitás kiválasztása  
- `random.shuffle()` – lista keverése  
- `random.randint()` – véletlen mennyiség generálása  

(Ez a bemutatandó modul.)

#### `datetime`
- `datetime.datetime.now()` – aktuális idő lekérése  
- `strftime()` – formázott idő kiírása  

---

### 🔹 2. Saját modul 

#### `KM_utils.py`

Függvényei:

- `km_calculate_calories(amount, intensity, unit)`  
  Kalória becslése a megadott paraméterek alapján.

- `km_current_time_text()`  
  Formázott időbélyeg előállítása.

- `km_default_exercises()`  
  Alapértelmezett gyakorlatlista visszaadása.

- `km_append_workout_line(filename, line)`  
  Egy edzésnapló-sor fájlba írása.

---

### 🔹 3. Saját osztály 

#### `KMWorkoutApp`

Feladata:

- a teljes grafikus felület felépítése,
- felhasználói interakciók kezelése,
- lista frissítése,
- események kezelése,
- edzések fájlba írása.

Metódusai:

- `km_add_workout()` – új edzés felvétele  
- `km_add_workout_event(event)` – Enter lenyomásának kezelése  
- `km_random_workout()` – véletlen edzésötlet generálása

---


