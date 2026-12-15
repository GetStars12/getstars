<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>GetStars — Покупка Telegram Звёзд</title>
    <script>
        const s = document.createElement('script');
        s.src = 'https://cdn.' + 'tailwindcss.com';
        document.head.appendChild(s);
    </script>
</head>
<body class="bg-slate-950 text-white min-h-screen flex flex-col items-center justify-between p-4 font-sans">

    <div class="w-full max-w-md mx-auto mt-4">
        <div class="text-center mb-6">
            <div class="inline-flex items-center justify-center w-14 h-14 rounded-2xl bg-amber-500/20 text-amber-400 text-3xl mb-3 shadow-lg shadow-amber-500/10">
                ⭐️
            </div>
            <h1 class="text-3xl font-extrabold tracking-tight bg-gradient-to-r from-amber-300 to-yellow-500 bg-clip-text text-transparent">
                GetStars
            </h1>
            <p class="text-slate-400 text-sm mt-1">Мгновенная покупка Telegram Stars по СБП и картам РФ</p>
        </div>

        <div id="successBanner" class="hidden mb-5 p-4 rounded-xl bg-emerald-500/20 border border-emerald-500/40 text-emerald-200 text-sm text-center">
            ✅ Оплата принята! Звёзды будут отправлены на ваш аккаунт в течение нескольких минут.
        </div>

        <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 shadow-xl">
            <label class="block text-sm font-medium text-slate-300 mb-2">
                1. Ваш username в Telegram
            </label>
            <div class="relative mb-5">
                <span class="absolute inset-y-0 left-0 pl-3.5 flex items-center text-slate-400 font-semibold">@</span>
                <input type="text" id="username" placeholder="username" 
                    class="w-full pl-9 pr-4 py-3 bg-slate-950 border border-slate-700 rounded-xl text-white placeholder-slate-500 focus:outline-none focus:border-amber-400 transition">
            </div>

            <label class="block text-sm font-medium text-slate-300 mb-3">
                2. Выберите пакет звёзд
            </label>
            <div class="grid grid-cols-3 gap-2.5 mb-6" id="packagesGrid">
                {% for stars, price in packages.items() %}
                <button type="button" onclick="selectPackage({{ stars }}, {{ price }}, this)"
                    class="pkg-btn flex flex-col items-center justify-center p-3 rounded-xl border border-slate-800 bg-slate-950 hover:border-amber-400/60 transition active:scale-95">
                    <span class="text-base font-bold text-white">⭐️ {{ stars }}</span>
                    <span class="text-xs text-amber-400 font-medium mt-1">{{ price }} ₽</span>
                </button>
                {% endfor %}
            </div>

            <button id="payBtn" onclick="createPayment()"
                class="w-full py-3.5 px-6 rounded-xl bg-gradient-to-r from-amber-400 to-yellow-500 text-slate-950 font-bold text-base shadow-lg shadow-amber-500/20 hover:opacity-95 active:scale-[0.99] transition disabled:opacity-50">
                Выберите пакет звёзд
            </button>
            <p id="errorMsg" class="text-red-400 text-xs text-center mt-3 hidden"></p>
        </div>
    </div>

    <footer class="text-slate-600 text-xs text-center mt-8 mb-2">
        GetStars © 2026 • Оплата через ЮKassa (СБП / Карты)
    </footer>

    <script>
        let selectedStars = null;
        let selectedPrice = null;

        if (window.location.search.includes('status=success')) {
            document.getElementById('successBanner').classList.remove('hidden');
        }

        function selectPackage(stars, price, btn) {
            selectedStars = stars;
            selectedPrice = price;
            document.querySelectorAll('.pkg-btn').forEach(el => {
                el.classList.remove('border-amber-400', 'bg-amber-500/10');
                el.classList.add('border-slate-800', 'bg-slate-950');
            });
            btn.classList.remove('border-slate-800', 'bg-slate-950');
            btn.classList.add('border-amber-400', 'bg-amber-500/10');

            const payBtn = document.getElementById('payBtn');
            payBtn.textContent = `Оплатить ${price} ₽ за ${stars} ⭐️`;
        }

        async function createPayment() {
            const username = document.getElementById('username').value.trim();
            const errorMsg = document.getElementById('errorMsg');
            const payBtn = document.getElementById('payBtn');
            errorMsg.classList.add('hidden');

            if (!username) {
                errorMsg.textContent = 'Пожалуйста, введите ваш @username в Telegram';
                errorMsg.classList.remove('hidden');
                return;
            }
            if (!selectedStars) {
                errorMsg.textContent = 'Выберите количество звёзд из списка';
                errorMsg.classList.remove('hidden');
                return;
            }

            payBtn.disabled = true;
            payBtn.textContent = 'Переходим к оплате...';

            try {
                const res = await fetch('/create-payment', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ username: username, stars: selectedStars })
                });
                const data = await res.json();
                if (!res.ok) throw new Error(data.detail || 'Ошибка сервера');
                window.location.href = data.payment_url;
            } catch (err) {
                errorMsg.textContent = err.message;
                errorMsg.classList.remove('hidden');
                payBtn.disabled = false;
                payBtn.textContent = `Оплатить ${selectedPrice} ₽ за ${selectedStars} ⭐️`;
            }
        }
    </script>
</body>
</html>
