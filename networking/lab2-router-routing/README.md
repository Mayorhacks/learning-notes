# Lab 2: Routing Between Three Networks

## Goal
Connect three separate networks with one router and see how packets cross it.

## Topology
![topology](images/diagram.png.png)

One router (Router1), three switches, three PCs. Each switch connects one PC to one router port.

## Addressing
| Device | IP address | Mask | Gateway |
|---|---|---|---|
| PC1 | 15.0.0.1 | 255.0.0.0 | 15.255.255.254 |
| PC2 | 182.98.0.1 | 255.255.0.0 | 182.98.255.254 |
| PC3 | 201.191.20.1 | 255.255.255.0 | 201.191.20.254 |

| Router port | IP address | Mask | Connected to |
|---|---|---|---|
| Gig0/0 | 15.255.255.254 | 255.0.0.0 | Switch1 |
| Gig0/1 | 201.191.20.254 | 255.255.255.0 | Switch3 |
| Gig0/2 | 182.98.255.254 | 255.255.0.0 | Switch2 |

## What I did
1. Cabled the router to three switches and gave each PC a static IPv4 address.
2. Set an IP address on each router interface and turned it on with `no shutdown`.
3. Set each PC's default gateway to the router address on its own link.
4. Tested with ping, then watched the packets in Simulation mode.

## Problems I hit and how I fixed them
1. **No gateway on the PCs.** Pings to other networks failed because the PCs did not know where to send them. I added the default gateway.
2. **Router addresses on the wrong ports.** Two interfaces had each other's network, so the router and the PCs were on different networks. I swapped the addresses after checking the wiring.

## What I observed
- PC1 sent an ARP request for its gateway, not for PC3.
- The router made its own ARP request on PC3's side.
- The MAC addresses changed at the router, but the IP addresses stayed the same.
- The TTL dropped by 1 after the router.

![simulation](images/ddiagram.png.png)
![ping](images/gig.png)

## Commands used
- Router: `show ip interface brief`, `show ip route`
- PC: `ipconfig`, `ping`, `arp -d`

## What I learned
- A PC sends traffic for another network to its default gateway.
- A router joins different networks, and each interface needs an address in the network it faces.
- Router interfaces are off until you use `no shutdown`.
- A wrong mask or address on one link makes the ping fail without a clear error.
