FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update \
    && apt-get install -y --no-install-recommends openssh-server sudo gcc \
    && rm -rf /var/lib/apt/lists/* \
    && mkdir -p /run/sshd \
    && useradd -m -s /bin/bash nova \
    && printf '%s\n' 'nova ALL=(root) NOPASSWD: /usr/bin/find' > /etc/sudoers.d/nova \
    && chmod 0440 /etc/sudoers.d/nova \
    && visudo -cf /etc/sudoers.d/nova \
    && sed -i 's/^#\?PasswordAuthentication .*/PasswordAuthentication yes/' /etc/ssh/sshd_config \
    && printf '%s\n' 'PermitRootLogin no' >> /etc/ssh/sshd_config

# This challenge intentionally contains a privilege-escalation path.
# Supply credentials and flag as local Docker secrets at runtime, never in this image.
COPY vault.c /tmp/vault.c
RUN gcc /tmp/vault.c -o /usr/local/bin/vault \
    && chmod 4755 /usr/local/bin/vault \
    && printf '%s\n' 'NIGHTFALL status: armed' > /opt/status.txt \
    && rm -f /tmp/vault.c

COPY entrypoint.sh /usr/local/sbin/entrypoint.sh
RUN chmod 0755 /usr/local/sbin/entrypoint.sh

EXPOSE 22
ENTRYPOINT ["/usr/local/sbin/entrypoint.sh"]
