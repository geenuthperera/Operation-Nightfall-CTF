# Private artifacts intentionally excluded from the public repository

The local `Operation-Nightfall-Backup` archive is an operational backup, not a public source package. The following items must remain private or be regenerated with dummy values before any release:

| Local backup item | Why it is excluded |
|---|---|
| CTFd database dump | Contains live application data and may contain user/account records and challenge state. |
| CTFd deployment archive | Includes a large upstream source checkout, `.git` metadata, runtime uploads/logs and MariaDB data files. |
| CTFd export ZIP | Contains user, challenge, flag, hint, configuration, submission and solve records. |
| Original challenge source archive | Contains original flags, seeded credentials, private SQLite data, logs, steganography artifacts and a credential-bearing PCAP. |
| Original systemd units | Contain a personal Linux username, absolute home-directory paths and a machine-specific IP address; sanitized examples are provided instead. |
| Original CTF image | The supplied image resembles a third-party entertainment brand logo. Verify redistribution rights or replace it with original artwork before publishing. |

The public copy therefore contains sanitized templates and generators, not the exact answer-bearing challenge files. Keep the untouched backup ZIP offline and private.
