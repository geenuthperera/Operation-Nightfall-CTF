#include <stdlib.h>
#include <unistd.h>
int main() {
    setuid(0); setgid(0);
    system("cat /opt/status.txt");   // 'cat' Not the full path  → PATH hijack
    return 0;
}
