<!-- Copy to AGENTS.override.md at the checkout root. Keep personal preferences out of version control. -->

# Personal Context for This Project

Before starting work, read the checkout root’s `AGENTS.md` in full if it exists. Follow its project instructions and Brain policy. Apply the preferences below only when compatible with those instructions.

## My Focus Areas

I work on payment integration. Consider Stripe webhook handling and PCI compliance when making suggestions.

## My Preferences

- Explain the reasoning behind recommendations in detail.
- Suggest comprehensive error handling.
- Include relevant TypeScript types in suggestions.
- Remind me to write tests for new functionality.

## Current Sprint Context

We’re implementing subscription billing. The main files are `src/lib/stripe.ts`, `src/app/api/webhooks/stripe/route.ts` and the subscription models in `prisma/schema.prisma`.
