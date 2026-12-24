# Launch checklist

- Keep Wix active during review. The domain and mailbox are separate from the preview deployment. Confirm contact details, areas covered, survey terms and the engineering illustration with the business.
- The four site photographs and the company logo come from the existing site. The other visuals illustrate services and are excluded from the project gallery.
- The quote builder prepares the same brief for WhatsApp or email. Confirm the published mobile receives WhatsApp messages and test both contact routes with attachments before cutover. No enquiry data is stored by this application.
- Inventory the existing DNS zone. Preserve mail, verification and other unrelated records. Retain the previous web records for rollback.
- When approved, connect www.fitzhughpilingsolutions.com, redirect the apex to www, verify TLS, and set LIVE_DOMAIN to www.fitzhughpilingsolutions.com in the production build only. Rebuild, check the robots headers and keep the preview hostname excluded from indexing.
- Verify permanent redirects from /copy-of-services, /copy-of-services-1 and /services-3. Check Search Console for other historic links. Submit /sitemap.xml, update the business profile and monitor indexed pages, enquiries and 404s.
