import os
import shutil
## os.chdir used to change directory
fileter=os.walk(r'F:\Python\Challenges\Challenges')
for current_path,folder_names,file_names in fileter:
    print(f'current path : {current_path}')
    print(f'folder names : {folder_names}')
    print(f'file_names : {file_names}')

# os.mkdir('empty_folder')
# os.makedirs('new_file/new')
# os.rmdir('empty_folder')
# f=open('csv_empty_file.csv','w').close()
# os.makedirs('folder3'/'favmov4')
# shutil.rmtree('new_file')                             # write copy only if copy item is file.
# shutil.copytree('empty_folder','folder3/empty_folder')  # write copy tree if copy item is folder.
# shutil.move('empty_folder','fav_mov')    # if you want to move file/foler in another folder.
# shutil.copy('os2.py','fav_mov/os3.py')  # copy file into another directory.