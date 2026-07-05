{% extends "base.html" %}
{% block title %}Checkout — CHINDOREN{% endblock %}
{% block content %}

<div class="container" style="padding-top:40px; padding-bottom:90px;">
  <span class="eyebrow">Checkout</span>
  <h1 style="font-family:var(--display); font-size:clamp(32px,5vw,52px); margin:6px 0 30px;">Checkout</h1>

  <div class="checkout-layout">
    <form method="post" action="{{ url_for('checkout') }}">
      <h3 style="font-family:var(--display); font-size:20px; margin-bottom:16px;">Shipping Info</h3>
      <div class="form-grid">
        <div class="field full">
          <label for="name">Nama Lengkap</label>
          <input type="text" id="name" name="name" required placeholder="Farrel Ghifari">
        </div>
        <div class="field full">
          <label for="email">Email</label>
          <input type="email" id="email" name="email" required placeholder="kamu@email.com">
        </div>
        <div class="field full">
          <label for="address">Alamat</label>
          <textarea id="address" name="address" rows="3" required placeholder="Jalan, nomor rumah, kecamatan"></textarea>
        </div>
        <div class="field">
          <label for="city">Kota</label>
          <input type="text" id="city" name="city" required placeholder="Jakarta">
        </div>
        <div class="field">
          <label for="postal">Kode Pos</label>
          <input type="text" id="postal" name="postal" required placeholder="12345">
        </div>
        <div class="field">
          <label for="phone">No. HP</label>
          <input type="tel" id="phone" name="phone" required placeholder="08xxxxxxxxxx">
        </div>
      </div>

      <h3 style="font-family:var(--display); font-size:20px; margin:30px 0 16px;">Payment Method</h3>
      <div class="pay-options">
        <label class="pay-option">
          <input type="radio" name="payment_method" value="transfer" checked>
          <div>
            <div class="pm-name">Bank Transfer</div>
            <div class="pm-note">BCA / Mandiri / BRI — konfirmasi manual</div>
          </div>
        </label>
        <label class="pay-option">
          <input type="radio" name="payment_method" value="qris">
          <div>
            <div class="pm-name">QRIS</div>
            <div class="pm-note">Scan &amp; bayar instan</div>
          </div>
        </label>
        <label class="pay-option">
          <input type="radio" name="payment_method" value="cod">
          <div>
            <div class="pm-name">Cash on Delivery</div>
            <div class="pm-note">Bayar saat barang sampai</div>
          </div>
        </label>
      </div>

      <button type="submit" class="btn btn-primary btn-block" style="margin-top:26px;">Place Order — {{ format_price(total) }}</button>
    </form>

    <div class="summary-box">
      <h3>Order Summary</h3>
      {% for item in items %}
      <div class="mini-line">
        <span>{{ item.product.name }} ({{ item.qty }}x)<br><span class="dim mono" style="font-size:11px;">{{ item.color }} / {{ item.size }}</span></span>
        <strong>{{ format_price(item.line_total) }}</strong>
      </div>
      {% endfor %}
      <div class="summary-row" style="margin-top:10px;"><span>Subtotal</span><span class="mono">{{ format_price(subtotal) }}</span></div>
      <div class="summary-row"><span>Shipping</span><span class="mono">{{ 'FREE' if shipping == 0 else format_price(shipping) }}</span></div>
      <div class="summary-row total"><span>Total</span><span class="mono">{{ format_price(total) }}</span></div>
    </div>
  </div>
</div>

{% endblock %}
