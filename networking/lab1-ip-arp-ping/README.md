# Lab 1: IP, ARP and Ping[a small local network]

## Goal
See how devices on the same network find each other and exchange frames.

## Topology
![topology](images/topology.png)

Two switches connected together, with two PCs on each switch.

## Addressing
| Device | IPv4 address | Subnet mask |
|---|---|---|
| PC5 | 192.168.1.1 | 255.255.255.0 |
| PC6| 192.168.1.2 | 255.255.255.0 |
| PC7| 192.168.1.3 | 255.255.255.0 |
| PC8 | 192.168.1.4 | 255.255.255.0 |

## What I did
1. Built the topology with two 2960 switches and four PCs.
2. Set static IPv4 addresses on every PC.
3. Cleared the ARP table with `arp -d` and pinged PC5 to PC7 in Simulation mode.
4. repeated same later for PC6 AND PC8

## What I observed
- The ARP request was a broadcast, so the switches flooded it to every PC.
- PC6 and PC8 dropped it because the IP was not theirs.
- Only PC7 replied, and the reply went back only to PC5.
- After ARP, the ping traveled only along PC5, Switch1, Switch2, PC7.
- i repeated same steo for pc 6 and 8.
- the Arp and the ping was succesfull as well.

## Commands used
- 'ping <ip addressed > 
- `arp -d` and `arp -a` on the PCs
- `show mac address-table` on the switch

## What I learned
Broadcasts reach everyone, which is why ARP can be spoofed. Unicast traffic goes only to the right port.
