# 42 Common Core

[![namykim's 42 stats](https://badge.mediaplus.ma/darkblue/namykim)](https://profile.intra.42.fr/users/namykim)

## About 42

42 is a tuition-free, peer-to-peer programming school with no teachers and no lectures. Students learn by completing projects, evaluating each other's code, and collaborating. Admission requires passing "The Piscine" — a 4-week intensive C programming bootcamp.

## Curriculum Progress

```mermaid
graph LR
    subgraph "Milestone 0"
        libft["✅ libft"]
    end
    subgraph "Milestone 1"
        ft_printf["✅ ft_printf"]
        gnl["✅ get_next_line"]
        born2beroot["✅ born2beroot"]
    end
    subgraph "Milestone 2"
        push_swap["✅ push_swap"]
        pipex["✅ pipex"]
        fdf["✅ fdf"]
    end
    libft --> ft_printf
    libft --> gnl
    libft --> born2beroot
    ft_printf --> push_swap
    gnl --> push_swap
    born2beroot --> push_swap
    ft_printf --> pipex
    ft_printf --> fdf
```

✅ = completed

**Current progress: Milestone 0–2 complete.**

## Projects

| Milestone | Project | Score | Language | Summary |
|-----------|---------|-------|----------|---------|
| 0 | [libft](https://github.com/NoelClay/libft) | 100/100 | C | Custom C standard library |
| 1 | [born2beroot](https://github.com/NoelClay/B2BR) | — | VM/Shell | Linux system administration |
| 1 | [ft_printf](https://github.com/NoelClay/ft_printf) | — | C | printf reimplementation |
| 1 | [get_next_line](https://github.com/NoelClay/get_next_line) | — | C | File reading function |
| 2 | [push_swap](https://github.com/NoelClay/push_swap) | — | C | Stack sorting with limited operations |
| 2 | [pipex](https://github.com/NoelClay/pipex) | — | C | Unix pipe and redirection implementation |
| 2 | [fdf](https://github.com/NoelClay/FdF) | — | C | 3D wireframe renderer using MiniLibX |

> Table updated as projects are completed.

## Piscine

Before the Common Core, I completed the [42 Piscine](https://github.com/NoelClay/piscine) — a 4-week intensive C programming bootcamp that serves as 42's admission process.
