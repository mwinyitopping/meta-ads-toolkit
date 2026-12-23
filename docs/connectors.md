# Connect Claude to Meta Ads (optional)

You do not need this. Every skill works with an export, and an export is the quickest way to start. A connector only saves you the download: Claude reads the numbers from the platform itself.

Meta's own connector is in open beta. **It can create and edit campaigns, budgets included**, so read the three rules first. Everything here was read on Meta's and Claude's pages on 23 December 2026. It changes fast, so check the links.

Many other companies sell Meta Ads connectors. Those are not Meta's, and you would be giving that company access to your account.

## Three rules before you connect

1. **Read only, where you can.** Sign in with an account that can view and not edit, if you have one.
2. **Keep approval on.** In Claude, open [Connectors](https://claude.ai/customize/connectors), choose the connector, open **Permissions**, and set every tool that can change something to **Always ask**. Never pick "Always allow" for those. Do not use Research while such a tool is on, because Claude can use tools there without asking. ([Claude's steps](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork), [Claude's advice on custom connectors](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp))
3. **A person approves every budget change.** Better still, make it yourself in the ad platform. These skills only advise.

Whatever the connector reads goes to Claude, so check that your company allows it.

**How to add one in the Claude app:** open [Connectors](https://claude.ai/customize/connectors), click **Add**, then **Add custom connector**, and paste the address. The free plan allows one custom connector. On Team and Enterprise, an owner adds it first, in Organization settings.

**In Claude Code:** if you sign in with the same Claude account, connectors from the app show up by themselves. Type `/mcp` to see them.

## Meta Ads

**Address:** `https://mcp.facebook.com/ads`

**What it does:** reads campaigns, ad sets, ads and results. It can also create and edit them, change audiences and catalogs, and switch ads on. New campaigns start paused, but it can also edit ones that are already running.

**Steps**

1. In the Claude app, add a custom connector (see above) with the address and the name "Meta ads". Leave the advanced and sign in settings blank.
2. Click **Connect** and log in with the Facebook profile that has your ad accounts. Choose the accounts, review the permissions, and save. Meta says you need no developer account and no code.
3. **Block budget changes.** In Meta Business Suite, open Settings, then Integrations, then **Ads MCP server**. Choose the ad account and set "Edit or set budget" to **Blocked**. This needs full control of the business portfolio, and Meta says not everyone has it yet.
4. In Claude, set `ads_update_entity`, `ads_activate_entity`, and every tool with create, update, delete or boost in its name to **Always ask**. If you could not do step 3, this is your only guard.
5. In a new chat, ask: "What ad accounts do I have access to?" Then: "Show spend, results and cost per result by campaign for the last 30 days."

To remove it, disconnect it in Claude, then remove it under Business integrations on Facebook.

**In Claude Code without the app,** Meta asks for your own Meta developer app: `claude mcp add --transport http --client-id YOUR_META_APP_ID meta-ads https://mcp.facebook.com/ads`

Sources: [Meta's setup page](https://www.facebook.com/business/help/1456422242197840), [announcement](https://business.meta.com/news/meta-ads-ai-connectors/), [overview](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-overview), [setup](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-get-started), [tools](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-tools-ad-creation-and-management), [rules](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-rules-best-practices).
