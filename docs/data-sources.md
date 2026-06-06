# Data Sources

| Domain | Tables | Common profile fields |
| --- | --- | --- |
| identity | `SigninLogs`, `IdentityLogonEvents` | `UserPrincipalName`, `AccountUpn`, `IPAddress`, `Location`, `Application` |
| admin | `AuditLogs` | `InitiatedBy`, `TargetResources`, `ActivityDisplayName`, `LoggedByService` |
| endpoint | `DeviceProcessEvents` | `AccountUpn`, `InitiatingProcessAccountUpn`, `DeviceName`, `FileName`, `ProcessCommandLine` |
| network | `DeviceNetworkEvents` | `InitiatingProcessAccountUpn`, `RemoteUrl`, `RemoteIP`, `RemoteIPType`, `InitiatingProcessFileName` |
| email | `OfficeActivity`, `EmailEvents` | `UserId`, `MailboxOwnerUPN`, `RecipientEmailAddress`, `SenderFromAddress`, `ThreatTypes` |

Before promotion, confirm the target tenant collects each table and that retention supports the query's baseline and detection windows.
