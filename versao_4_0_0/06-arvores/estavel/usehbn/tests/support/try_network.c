/* SPDX-License-Identifier: AGPL-3.0-only
 * Controle negativo: cada API deve ser interceptada antes de usar a rede.
 * Os endereços são locais; mesmo uma falha do monitor não tenta rede externa.
 */
#include <sys/types.h>
#include <sys/socket.h>
#include <netinet/in.h>
#include <netdb.h>
#include <string.h>
int main(int argc, char **argv) {
    struct sockaddr_in address = {0};
    address.sin_family = AF_INET;
    address.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    address.sin_port = htons(9);
    if (argc != 2) return 2;
    if (!strcmp(argv[1], "socket")) (void)socket(AF_INET, SOCK_STREAM, 0);
    else if (!strcmp(argv[1], "connect")) (void)connect(-1, (struct sockaddr *)&address, sizeof(address));
    else if (!strcmp(argv[1], "sendto")) (void)sendto(-1, "", 0, 0, (struct sockaddr *)&address, sizeof(address));
    else if (!strcmp(argv[1], "sendmsg")) { struct msghdr msg = {0}; (void)sendmsg(-1, &msg, 0); }
    else if (!strcmp(argv[1], "getaddrinfo")) { struct addrinfo *out; (void)getaddrinfo("127.0.0.1", "9", 0, &out); }
    else return 2;
    return 0; /* Sem interceptação, o controle NÃO prova ausência de rede. */
}
