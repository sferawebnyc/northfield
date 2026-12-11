/*
 * Northfield featured product + free shipping bar (Horizon theme)
 * Ajax Cart API for add to cart, and Horizon's CartLinesUpdateEvent so the
 * theme's cart drawer and cart bubble update too.
 */
import { CartLinesUpdateEvent, StandardEvents } from '@shopify/events';

const root = window.Shopify?.routes?.root || '/';
const rate = () => Number(window.Shopify?.currency?.rate || 1);

function formatMoney(cents, format = '${{amount}}') {
  const fixed = (cents / 100).toFixed(2);
  const [whole, dec] = fixed.split('.');
  const group = (s, sep) => s.replace(/\B(?=(\d{3})+(?!\d))/g, sep);
  return format.replace(/\{\{\s*(\w+)\s*\}\}/, (_, kind) => {
    if (kind === 'amount_no_decimals') return group(whole, ',');
    if (kind === 'amount_with_comma_separator') return `${group(whole, '.')},${dec}`;
    if (kind === 'amount_no_decimals_with_comma_separator') return group(whole, '.');
    return `${group(whole, ',')}.${dec}`;
  });
}

async function getCart() {
  const res = await fetch(`${root}cart.js`, { headers: { Accept: 'application/json' } });
  return res.json();
}

class NfFreeShippingBar extends HTMLElement {
  connectedCallback() {
    this.msg = this.querySelector('.nf-fsb__msg');
    this.track = this.querySelector('.nf-fsb__track');
    this.fill = this.querySelector('.nf-fsb__fill');
    this.onUpdate = (e) => {
      if (e.promise) e.promise.then(() => this.refresh()).catch(() => {});
      else this.refresh();
    };
    document.addEventListener(StandardEvents.cartLinesUpdate, this.onUpdate);
    this.refresh();
  }
  disconnectedCallback() {
    document.removeEventListener(StandardEvents.cartLinesUpdate, this.onUpdate);
  }
  async refresh() {
    try { this.render(await getCart()); } catch (_) { /* keep server-rendered state */ }
  }
  render(cart) {
    const threshold = Math.round(Number(this.dataset.threshold) * rate());
    const remaining = Math.max(threshold - cart.total_price, 0);
    const pct = Math.min(100, Math.round((cart.total_price / threshold) * 100));
    this.fill.style.width = `${pct}%`;
    this.track.setAttribute('aria-valuenow', pct);
    this.classList.toggle('is-complete', remaining === 0);
    this.msg.textContent = remaining > 0
      ? this.dataset.messageProgress.replace('[amount]', formatMoney(remaining, this.dataset.moneyFormat))
      : this.dataset.messageDone;
  }
}
if (!customElements.get('nf-free-shipping-bar')) customElements.define('nf-free-shipping-bar', NfFreeShippingBar);

// Add to cart
document.addEventListener('submit', async (e) => {
  const form = e.target.closest('form[data-nf-ajax-add]');
  if (!form) return;
  e.preventDefault();
  const button = form.querySelector('[type="submit"]');
  const error = form.querySelector('.nf-fp__error');
  const data = new FormData(form);
  const quantity = Number(data.get('quantity')) || 1;
  const sectionIds = [...document.querySelectorAll('cart-items-component')]
    .map((el) => el.dataset.sectionId).filter(Boolean);
  if (sectionIds.length) data.append('sections', sectionIds.join(','));
  button.disabled = true;
  button.setAttribute('aria-busy', 'true');
  error.hidden = true;

  const deferred = CartLinesUpdateEvent.createPromise();
  form.dispatchEvent(new CartLinesUpdateEvent({
    action: 'add',
    context: 'product',
    lines: [{ merchandiseId: String(data.get('id')), quantity }],
    promise: deferred.promise,
  }));

  try {
    const res = await fetch(`${root}cart/add.js`, { method: 'POST', headers: { Accept: 'application/json' }, body: data });
    const body = await res.json();
    const cart = await getCart();
    deferred.resolve({
      cart: CartLinesUpdateEvent.createCartFromAjaxResponse(cart),
      detail: { items: cart.items, source: 'nf-featured-product', sourceId: form.id, itemCount: quantity, sections: body.sections, didError: !res.ok },
    });
    if (!res.ok) throw new Error(body.description || body.message || 'Could not add to cart');
    button.textContent = button.dataset.labelAdded;
    setTimeout(() => { button.textContent = button.dataset.labelAdd; }, 1600);
  } catch (err) {
    error.textContent = err.message;
    error.hidden = false;
  } finally {
    button.disabled = false;
    button.removeAttribute('aria-busy');
  }
});

// Variant picker
document.addEventListener('change', (e) => {
  const section = e.target.closest('[data-nf-section]');
  if (!section || e.target.type !== 'radio') return;
  const json = section.querySelector('[data-nf-variants]');
  if (!json) return;
  const variants = JSON.parse(json.textContent);
  const selected = [...section.querySelectorAll('.nf-fp__option')].map((fs) => fs.querySelector('input:checked')?.value);
  const variant = variants.find((v) => v.options.every((o, i) => o === selected[i]));
  const button = section.querySelector('.nf-fp__add');
  if (!variant) {
    if (button) { button.disabled = true; button.textContent = button.dataset.labelSoldout; }
    return;
  }
  const fmt = section.dataset.moneyFormat;
  section.querySelector('[data-nf-variant-id]').value = variant.id;
  const price = section.querySelector('[data-nf-price]');
  const compare = section.querySelector('[data-nf-compare]');
  const badge = section.querySelector('[data-nf-badge]');
  const onSale = variant.compare_at_price > variant.price;
  if (price) price.textContent = formatMoney(variant.price, fmt);
  if (compare) { compare.hidden = !onSale; if (onSale) compare.textContent = formatMoney(variant.compare_at_price, fmt); }
  if (badge) badge.hidden = !onSale;
  const img = section.querySelector('[data-nf-image]');
  if (img && variant.featured_image?.src) {
    img.removeAttribute('srcset');
    img.src = `${variant.featured_image.src}${variant.featured_image.src.includes('?') ? '&' : '?'}width=1400`;
  }
  if (button) {
    button.disabled = !variant.available;
    button.textContent = variant.available ? button.dataset.labelAdd : button.dataset.labelSoldout;
  }
  const url = new URL(window.location.href);
  if (url.pathname.includes('/products/')) { url.searchParams.set('variant', variant.id); history.replaceState({}, '', url); }
});
