# Ажил 3 — Playwright locator self-healing

- AI: ChatGPT
- Model: GPT-6
- Огноо: 2026-12-18

## Prompt

demo-v1.html болон demo-v2.html файлуудыг харьцуул.
Одоогийн Playwright тест #loginBtn locator ашигладаг.
v2 дээр энэ ID байхгүй болсон тул TimeoutError гарч байна.

Хоёр хувилбар дээр ажиллах боломжтой locator санал болго.
Мөн Playwright-ийн семантик getByRole locator-ийг санал болго.

## AI-ийн санал болгосон locator

page.locator('button').filter({ hasText: 'Нэвтрэх' })

## Семантик locator

page.getByRole('button', { name: 'Нэвтрэх' })

## Оюутны туршилтын үр дүн

- v1: гурван locator бүгд амжилттай.
- v2: ID locator TimeoutError өгсөн.
- v2: AI text-based locator амжилттай.
- v2: Role locator амжилттай.

## Дүгнэлт

HTML-ийн ID өөрчлөгдөхөд хуучин locator ажиллахаа больсон.
Text-based болон semantic locator хоёр хувилбарт ажилласан.
