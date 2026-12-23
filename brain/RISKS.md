# RISKS (2026-12-23)
- R-KSS-001: Identifiable students, likely minors, appear on the site and in the share image. The owner reports authorisation; nothing in writing is recorded. Get the head teacher's written approval.
- R-KSS-002: Medium-confidence facts in FACTS need the school's confirmation.
- R-KSS-003: Fees change. Update tools/build.py when the school posts new ones.
- R-KSS-004: Search tags point to the dev address. Change BASE when the school's domain is ready.
- R-KSS-005: proposal.html, with its audit of the school's online presence, is publicly reachable.
- Amendment to R-KSS-005 (2026-12-23): proposal.html removed from the live site. It stays in the public repo's git history and in older Vercel deployments, which need a Vercel login.
