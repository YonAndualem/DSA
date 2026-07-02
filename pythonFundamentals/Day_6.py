if __name__ == '__main__':
    N = int(input())
    res = []
    for _ in range(N):
        command = input().split()
        cmd_type = command[0]
        
        if cmd_type == "insert":
            res.insert(int(command[1]), int(command[2]))
        elif cmd_type == "print":
            print(res)
        elif cmd_type == "remove":
            res.remove(int(command[1]))
        elif cmd_type == "append":
            res.append(int(command[1]))
        elif cmd_type == "sort":
            res.sort()
        elif cmd_type == "pop":
            res.pop()
        elif cmd_type == "reverse":
            res.reverse()