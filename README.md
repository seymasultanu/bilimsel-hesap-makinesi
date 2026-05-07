# Bilimsel Hesap Makinesi

Türev, integral ve fonksiyon grafiği desteği olan, modern tasarımlı bilimsel
hesap makinesi. Python + CustomTkinter ile yazıldı.

## Özellikler

- **Bilimsel fonksiyonlar:** sin, cos, tan, log, ln, karekök (√), üs alma, π, e
- **Türev hesaplama:** sembolik türev (`sympy` ile)
- **İntegral hesaplama:** belirsiz integral
- **Fonksiyon grafiği:** matplotlib ile gömülü grafik paneli
- **Lüks tasarım:** krem arka plan, şampanya altını ve lacivert vurgular

## Kurulum

```bash
pip install -r requirements.txt
```

## Çalıştırma

```bash
python bilimsel_hesap_makinesi.py
```

## Kullanım

**Hesap makinesi:** Soldaki tuş takımıyla normal hesaplama yapabilirsin.
Örnek: `√` `1` `6` `)` `=` → 4

**Fonksiyon analizi:** Sağdaki "f(x) =" kutusuna fonksiyon yaz, sonra:
- **Türev al** → türevi gösterir
- **İntegral al** → integrali gösterir
- **Grafik çiz** → grafiği alttaki panele çizer

Fonksiyon yazarken Python sözdizimi kullan: `x**2`, `sin(x)`, `sqrt(x)`,
`x**3 + 2*x` gibi.

## Gerekli kütüphaneler

- `customtkinter` — modern arayüz
- `sympy` — sembolik matematik (türev, integral)
- `matplotlib` — grafik çizimi
- `numpy` — sayısal hesaplama
