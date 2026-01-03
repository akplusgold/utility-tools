#!/usr/bin/python3

import hashlib, sys, os
import base64

'''
 *************************************************************
 *                                                           *
 *	Author:  Zubair Hossain	   							     *
 *	License: GPLv3		   								     *
 *	Date:	 2026/01/03		   								 *
 *                                                           *
 *  Comment: This tool was coded in a rush, it's intended    *
 *           to make the process of hashing easier for       *
 *           blog posts. Besides hashing & b64 of text,      *
 *           a file with .b64 is created in local path       *
 *           holding the base64 content                      *
 *                                                           *
 *************************************************************
'''

def print_help():
    print_header()
    print('    Usage: ./%s [file name] ' % sys.argv[0]);

def print_header():
    print('\n  *** Post Integrity Checking Tool v1.0 ***');

def main():

    if (len(sys.argv) == 2): 
        
        if (os.path.isfile(sys.argv[1])):

            fh = open(sys.argv[1], 'rb')

            try:
                data = fh.read().strip()
            except Exception:
                pass

            fh.close()

            print_header()

            digest = hashlib.sha256(data).hexdigest();
            print('\n  sha256: %s' % digest);
            data_b64 = base64.b64encode(data);
            print('  base64 hash: %s\n' % hashlib.sha256(data_b64).hexdigest());
            print('  base64: %s' % data_b64.decode('utf-8'));

            ## plaintext file could be in different folder, 
            ##  so we write b64 encoded file in current folder
            fn = '%s.b64' % os.path.basename(sys.argv[1]);

            fw = open(fn, 'wb')

            try:
                fw.write(data_b64)
            except Exception:
                pass

            fw.close()

        else:
            print('[-] No file found');
    else:
        print_help()


if __name__ == '__main__':
    main()
