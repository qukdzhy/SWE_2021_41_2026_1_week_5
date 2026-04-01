def isHappy(n):
  nono = set()
  while n != 1:
    if n in nono:
      return False

    nono.add(n)
    total_sum = 0

    for digit_char in str(n):
      digit = int(digit_char)
      total_sum += digit ** 2

    n = total_sum

  return True

if __name__ == "__main__":
    sample0_output = isHappy(19)
    sample1_output = isHappy(2)
    with open("/app/bind_mount/output.txt", "w") as f:
        f.write(f"19: {sample0_output}\n")
        f.write(f"2: {sample1_output}\n")
    print("Results saved to /app/bind_mount/output.txt")