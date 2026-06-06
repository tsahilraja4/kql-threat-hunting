# Detection Map

| Detection intent | Domain | Primary tables | Query |
| --- | --- | --- | --- |
| New country for a user profile | identity | `SigninLogs` | `queries/identity/signin-new-country-after-baseline.kql` |
| Failures then success from same IP | identity | `SigninLogs` | `queries/identity/failures-then-success-same-ip.kql` |
| Privileged or app-consent change tied to profile | admin | `AuditLogs` | `queries/admin/privileged-change-for-profile.kql` |
| Suspicious scripting execution by user | endpoint | `DeviceProcessEvents` | `queries/endpoint/encoded-powershell-for-profile.kql` |
| Rare external destination used by user | network | `DeviceNetworkEvents` | `queries/network/rare-outbound-domain-for-profile.kql` |
| Mailbox forwarding or inbox rule creation | email | `OfficeActivity` | `queries/email/mailbox-forwarding-change-for-profile.kql` |

Use ATT&CK tags as secondary indexing metadata, not as the primary folder structure.
