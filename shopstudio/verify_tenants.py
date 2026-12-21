"""Read only the disposable LocalDB fixture via the installed Windows application."""
import json
import os
from pathlib import Path
import subprocess
import sys


def main(target):
    if (os.name != 'nt' or os.environ.get('GITHUB_ACTIONS') != 'true'
            or os.environ.get('RUNNER_ENVIRONMENT') != 'github-hosted'):
        raise RuntimeError('Expected GitHub-hosted Windows runner.')
    instance = 'HKShopCI362'
    marker = (Path(os.environ['LOCALAPPDATA']) / 'Microsoft/Microsoft SQL Server Local DB/Instances'
              / instance / 'studio-ci-owner.txt')
    stamp = '-'.join(os.environ[key] for key in ('GITHUB_RUN_ID', 'GITHUB_RUN_ATTEMPT', 'GITHUB_JOB'))
    if marker.read_text(encoding='utf-8-sig') != stamp:
        raise RuntimeError('Missing isolated test databases.')
    server = '(localdb)\\' + instance
    program = target / 'jtl-bridge' / 'ShopJtl.exe'

    def read(action, db, user=0, tenant=None, allowed=True):
        request = dict(Server=server, Database=db, Action=action, UserId=user, LiveMode=True,
                       TrustCertificate=True, User='', Password='')
        if tenant is not None:
            request['UserMandant'] = tenant
        call = subprocess.run([program, '--read'], input=json.dumps(request), encoding='utf-8',
                              capture_output=True, timeout=60, check=True)
        result = json.loads(call.stdout)
        if result.get('Ok') is not allowed or (not allowed and result.get('Rows')):
            raise RuntimeError(f'{db}, {action}, user {user}, tenant {tenant}: {result.get("Message")!r}')
        return result

    for db, tenant, uid, other, other_tenant, label, channel in [
        ('Mandant_1', 42, 7, 8, 17, 'Test 7', 'A'),
        ('Mandant_2', 17, 8, 7, 42, 'ci8', 'B'),
    ]:
        listing = read('users', db)
        users = listing['Users']
        if (listing['Database'] != db or listing['Server'] != server or len(users) != 1
                or users[0]['Id'] != uid or users[0]['UserMandant'] != tenant
                or label not in users[0]['Label']):
            raise RuntimeError(f'{db} returned the wrong users or tenant.')
        read('probe', db, uid, tenant)
        rows = read('sales-channels', db, uid, tenant)['Rows']
        if rows != [[1, 'Shop ' + channel, 'https://' + channel.lower() + '.example']]:
            raise RuntimeError(f'{db} did not return its own shop.')
        for who, key in [(other, tenant), (9, tenant), (10, tenant), (uid, other_tenant),
                         (uid, None), (uid, 0), (0, tenant)]:
            read('probe', db, who, key, allowed=False)
        read('sales-channels', db, other, tenant, allowed=False)
        read('sales-channels', db, uid, None, allowed=False)
    print('SQL LocalDB OK: Mandant_1 and Mandant_2, central users, shop isolation, denied access.')


if __name__ == '__main__':
    main(Path(sys.argv[1]))
