# Design decisions and implementation differences

The Assignment 01 report is the approved design baseline. The following items should be kept explicit when explaining the final implementation.

## Verified differences

1. **Virtualization platform:** the Assignment 01 report describes VMware, while the final working lab was built in Oracle VirtualBox. The team should state its actual reason for this change rather than assume one.
2. **Challenge service management:** the final service configuration uses systemd for Stages 1, 4 and 5, while Stage 6 runs in Docker. Stage 2 and Stage 3 are delivered as linked challenge artifacts. This is more specific than describing every challenge as an individually containerized service.
3. **CTFd version metadata:** the Assignment 01 report, `pyproject.toml`, and runtime module in the saved CTFd source show different patch versions. Verify the running instance before selecting the final version label for this portfolio.
4. **Network check scope:** the saved Kali script validates the absence of a default IPv4 route. This should be described as one isolation check, not as proof of complete network isolation.

## Documentation guidance

When publishing or presenting the implementation, explain:

- why VirtualBox was used instead of the originally proposed VMware environment;
- why Stages 1, 4, and 5 are systemd-managed host services while Stage 6 is containerized;
- which VirtualBox adapters were enabled in the final play configuration;
- which recovery operations were tested, and how clean state was confirmed.

Do not claim a reason or test result that the project team cannot substantiate.
