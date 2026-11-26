/* SPDX-License-Identifier: AGPL-3.0-only
 * Instrumentação exclusiva de teste de J1.4. Intercepta APIs libc; não é
 * sandbox contra chamadas de sistema deliberadas nem parte do produto.
 */
#include <sys/types.h>
#include <sys/socket.h>
#include <netdb.h>
#include <unistd.h>

#ifdef __APPLE__
#define FN(name) denied_##name
#define HOOK(name) \
    __attribute__((used)) static struct { const void *replacement; const void *original; } \
    hook_##name __attribute__((section("__DATA,__interpose"))) = \
    { (const void *)&FN(name), (const void *)&name };
#else
#define FN(name) name
#define HOOK(name)
#endif

static int denied(void) { _exit(97); }
int FN(socket)(int domain, int type, int protocol) { return denied(); }
HOOK(socket)
int FN(connect)(int fd, const struct sockaddr *address, socklen_t size) { return denied(); }
HOOK(connect)
ssize_t FN(sendto)(int fd, const void *buffer, size_t size, int flags,
                  const struct sockaddr *address, socklen_t length) { return denied(); }
HOOK(sendto)
ssize_t FN(sendmsg)(int fd, const struct msghdr *message, int flags) { return denied(); }
HOOK(sendmsg)
int FN(getaddrinfo)(const char *node, const char *service,
                    const struct addrinfo *hints, struct addrinfo **result) { return denied(); }
HOOK(getaddrinfo)
#ifdef __APPLE__
int FN(connectx)(int fd, const sa_endpoints_t *endpoints, sae_associd_t assoc,
                 unsigned int flags, const struct iovec *iov, unsigned int count,
                 size_t *length, sae_connid_t *connection) { return denied(); }
HOOK(connectx)
#endif
