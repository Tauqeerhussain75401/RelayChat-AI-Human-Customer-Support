# Shopify app

Built in phase 1 from Shopify's official CLI template (React Router, which replaced the
Remix template). It needs your Shopify Partner account, so it is generated on your machine:

```bash
cd apps
npm init @shopify/app@latest -- --name shopify-app
```

Then, in `shopify.app.toml`, set the webhook subscriptions the backend handles:
`orders/create`, `orders/updated`, `orders/cancelled`, `app/uninstalled`, and the three
mandatory privacy topics `customers/data_request`, `customers/redact`, `shop/redact`.

Keep this app thin. It handles install, OAuth and the plan page, and forwards everything else
to the FastAPI backend.

Before phase 1 starts, request **protected customer data** access (name, phone, address) in the
Partner Dashboard. Without it, order webhooks arrive with those fields redacted.
