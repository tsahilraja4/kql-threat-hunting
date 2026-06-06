# KQL Threat Hunting

Simple KQL hunting queries for Microsoft Sentinel and Microsoft Defender XDR.

## Queries

- `queries/new-country-signin.kql`
- `queries/failures-then-success-same-ip.kql`
- `queries/privileged-change-for-user.kql`
- `queries/encoded-powershell.kql`
- `queries/rare-outbound-domain.kql`
- `queries/mailbox-forwarding-change.kql`

Open a file, change the `target_upn` or `target_identity`, and run it.
