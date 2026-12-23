import nmap

nm = nmap.PortScanner()
target = "127.0.0.1"
options = "-sV -sC scan_results"

nm.scan(target, arguments=options)

for host in nm.all_hosts():
    print("Host: %s (%s)" % (host, nm[host].hostname()))
    print("State: %s" % nm[host].state())
    for proto in nm[host].all_protocols():
        print("Protocol: %s" % proto)
        lport = nm[host][proto].keys()
        for port in lport:
            print("Port: %s\tState: %s" % (port, nm[host][proto][port]['state']))