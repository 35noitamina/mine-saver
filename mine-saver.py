import shutil
import os
import time
path = ""
with open('./path') as f:
  for line in f:
    path = line

def copye(src, dst):
  files_to_copy = []
  total_size = 0
  
  for dirpath, dirnames, filenames in os.walk(src):
    rel_path = os.path.relpath(dirpath, src)
    dst_dir = os.path.join(dst, rel_path)
    
    for f in filenames:
      src_file = os.path.join(dirpath, f)
      dst_file = os.path.join(dst_dir, f)
      if not os.path.exists(dst_file) or os.path.getmtime(src_file) != os.path.getmtime(dst_file):
        files_to_copy.append((src_file, dst_file))
        total_size += os.path.getsize(src_file)

  if not files_to_copy:
    print("変更はありませんでした。")
    return

  copied_size = 0
  start_time = time.time()

  for src_file, dst_file in files_to_copy:
    os.makedirs(os.path.dirname(dst_file), exist_ok=True)
    shutil.copy2(src_file, dst_file)
    copied_size += os.path.getsize(src_file)
    
    elapsed = time.time() - start_time
    speed = copied_size / elapsed if elapsed > 0 else 0
    eta = (total_size - copied_size) / speed if speed > 0 else 0
    
    print(f"\r進捗: {copied_size/total_size*100:5.1f}% | 残り約 {eta:.1f}s", end="")

print("Welcome to mine-saver!")

savef = r'.\save'
os.makedirs(savef, exist_ok=True)

while True:
  inp = input(">>").split(" ")
  
  if len(inp) >= 2 and inp[0] == "backup":
    t = input("バックアップをしますか?y/n\n>>")
    if t == "y":
      original = rf'{path}{inp[1]}'
      copyto = rf'.\save\{inp[1]}'
      if not os.path.exists(original):
        print("ワールドが見つかりませんでした。")
        continue
      
      print("バックアップを作成しています…")
      copye(original, copyto)
      print("\nバックアップが完了しました")
      
  elif len(inp) >= 2 and inp[0] == "load":
    t2 = input("バックアップから復元しますか?(最新の状態が失われます!!)y/n\n>>")
    if t2 == "y":
      original = rf'{path}{inp[1]}'
      copyto = rf'.\save\{inp[1]}'
      if not os.path.exists(copyto):
        print("バックアップが見つかりませんでした。")
        continue

      print("復元しています…")
      copye(copyto, original)
      print("\n復元が完了しました。")
