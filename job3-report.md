# Ажил 3 — Playwright locator self-healing

## Зорилго
HTML-ийн бүтэц өөрчлөгдөхөд Playwright тестийн locator ажиллах
эсэхийг шалгаж, тогтвортой locator сонгох.

## Туршилтын орчин
- Framework: Playwright
- Browser: Chromium
- Хувилбарууд: demo-v1.html, demo-v2.html

## Туршилтын үр дүн

| Locator | demo-v1 | demo-v2 |
|---|---|---|
| #loginBtn | Passed | Failed |
| Text-based locator | Passed | Passed |
| getByRole('button', { name: 'Нэвтрэх' }) | Passed | Passed |

## Илэрсэн асуудал
demo-v2.html хувилбарт loginBtn ID устаж, товчны CSS class
өөрчлөгдсөн. Иймээс #loginBtn locator элемент олж чадаагүй
бөгөөд TimeoutError гарсан.

## Шийдэл
Товчны текстээр хайдаг locator болон семантик getByRole locator
ашиглан дахин туршсан. Хоёр locator demo-v1 болон demo-v2
хувилбаруудад амжилттай ажилласан.

## Дүгнэлт
ID locator нь HTML-ийн ID өөрчлөгдөхөд эвдэрч байна.
Text-based болон getByRole locator нь хоёр хувилбарт ажилласан.
Энэ туршилтад getByRole locator нь товчны role болон нэрийг
ашигладаг тул семантик, ойлгомжтой сонголт байв.
