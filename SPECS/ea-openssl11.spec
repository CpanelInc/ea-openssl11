%define pkg_base ea-openssl11
%define provider cpanel
%global _prefix /opt/%{provider}/%{pkg_base}
%global _opensslconfdir %{_prefix}/etc

# end of distribution specific definitions

Summary:    Cryptography and SSL/TLS Toolkit
Name:       ea-openssl11
%global _path_version 1.1
Version:    1.1.1w
# Doing release_prefix this way for Release allows for OBS-proof versioning, See EA-4544 for more details
%define release_prefix 11
Release: %{release_prefix}%{?dist}.cpanel
License:    OpenSSL
Group:      System Environment/Libraries
URL:        https://www.openssl.org/
Vendor:     OpenSSL
Source0:    https://www.openssl.org/source/openssl-%{version}.tar.gz
BuildRoot:  %{_tmppath}/openssl-%{version}-%{release}-root-%(%{__id_u} -n)

Patch0: 0001-Add-shlib_variant-to-get-an-ea-specific-version-of-o.patch
Patch1: openssl-1.1.1w-cve-2023-5678.patch
Patch2: openssl-1.1.1w-cve-2024-0727.patch
Patch3: openssl-1.1.1w-cve-2024-4741.patch
Patch4: openssl-1.1.1w-cve-2024-5535-1.patch
Patch5: openssl-1.1.1w-cve-2024-5535-2.patch
Patch6: openssl-1.1.1w-cve-2024-5535-3.patch
Patch7: openssl-1.1.1w-cve-2024-5535-4.patch
Patch8: openssl-1.1.1w-cve-2024-5535-5.patch
Patch9: openssl-1.1.1w-cve-2024-5535-6.patch
Patch10: openssl-1.1.1w-cve-2024-5535-7.patch
Patch11: openssl-1.1.1w-cve-2024-5535-8.patch
Patch12: openssl-1.1.1w-cve-2024-9143.patch
Patch13: openssl-1.1.1w-cve-2024-13176.patch
Patch14: openssl-1.1.1w-cve-2025-9230.patch
Patch15: openssl-1.1.1w-cve-2026-22796.patch
Patch16: openssl-1.1.1w-cve-2025-69420.patch
Patch17: openssl-1.1.1w-cve-2025-69421.patch
Patch18: openssl-1.1.1w-cve-2025-68160.patch
Patch19: openssl-1.1.1w-cve-2025-69418.patch
Patch20: openssl-1.1.1w-cve-2025-69419.patch
Patch21: openssl-1.1.1w-cve-2026-22795.patch
Patch22: openssl-1.1.1w-cve-2026-28387.patch
Patch23: openssl-1.1.1w-cve-2026-28388.patch
Patch24: openssl-1.1.1w-cve-2026-28389.patch
Patch25: openssl-1.1.1w-cve-2026-28390.patch
Patch26: openssl-1.1.1w-cve-2026-45447.patch
Patch27: openssl-1.1.1w-cve-2026-34180.patch
Patch28: openssl-1.1.1w-cve-2026-7383.patch
Patch29: openssl-1.1.1w-cve-2026-9076.patch
Patch30: openssl-1.1.1w-cve-2026-42766.patch
Patch31: openssl-1.1.1w-cve-2026-54874.patch
Patch32: openssl-1.1.1w-cve-2026-63072.patch
Patch33: openssl-1.1.1w-cve-2026-84782.patch
Patch34: openssl-1.1.1w-cve-2026-35189.patch
Patch35: openssl-1.1.1w-cve-2026-54872.patch
Patch36: openssl-1.1.1w-cve-2026-75806.patch
Patch37: openssl-1.1.1w-cve-2026-77696.patch
Patch38: openssl-1.1.1w-cve-2024-2511.patch
Patch39: openssl-1.1.1w-cve-2026-107496.patch
Patch40: openssl-1.1.1w-cve-2026-107493.patch
Patch41: openssl-1.1.1w-cve-2026-84786.patch



%description
The OpenSSL Project is a collaborative effort to develop a robust, commercial-grade, full-featured, and Open Source toolkit implementing the Transport Layer Security (TLS) and Secure Sockets Layer (SSL) protocols as well as a full-strength general purpose cryptography library. The project is managed by a worldwide community of volunteers that use the Internet to communicate, plan, and develop the OpenSSL toolkit and its related documentation.
OpenSSL is based on the excellent SSLeay library developed by Eric Young and Tim Hudson. The OpenSSL toolkit is licensed under an Apache-style license, which basically means that you are free to get and use it for commercial and non-commercial purposes subject to some simple license conditions.

%package devel
Summary: Files for development of applications which will use OpenSSL
Group: Development/Libraries
Requires: krb5-devel%{?_isa}, zlib-devel%{?_isa}
Requires: pkgconfig

%description devel
OpenSSL is a toolkit for supporting cryptography. The openssl-devel
package contains include files needed to develop applications which
support various cryptographic algorithms and protocols.

#%package static
#Summary:  Libraries for static linking of applications which will use OpenSSL
#Group: Development/Libraries
#Requires: %{name}-devel%{?_isa} = %{version}-%{release}
#
#%description static
#OpenSSL is a toolkit for supporting cryptography. The openssl-static
#package contains static libraries needed for static linking of
#applications which support various cryptographic algorithms and
#protocols.

%prep

%setup -q -n openssl-%{version}

%patch0 -p1
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1
%patch5 -p1
%patch6 -p1
%patch7 -p1
%patch8 -p1
%patch9 -p1
%patch10 -p1
%patch11 -p1
%patch12 -p1
%patch13 -p1
%patch14 -p1
%patch15 -p1
%patch16 -p1
%patch17 -p1
%patch18 -p1
%patch19 -p1
%patch20 -p1
%patch21 -p1
%patch22 -p1
%patch23 -p1
%patch24 -p1
%patch25 -p1
%patch26 -p1
%patch27 -p1
%patch28 -p1
%patch29 -p1
git apply --no-index --binary %{PATCH30}
%patch31 -p1
%patch32 -p1
%patch33 -p1
%patch34 -p1
%patch35 -p1
%patch36 -p1
%patch37 -p1
%patch38 -p1
%patch39 -p1
%patch40 -p1
%patch41 -p1

%build
# Force dependency resolution to pick /usr/bin/perl instead of /bin/perl
# This helps downstream users of our RPMS (see: EA-7468)

export PATH="/usr/bin:$PATH"
./config \
    -Wl,-rpath=%{_prefix}/%{_lib} \
    --prefix=%{_prefix} \
    --openssldir=%{_opensslconfdir}/pki/tls \
    no-ssl2 no-ssl3 shared -fPIC

make depend
make all

%install
rm -rf $RPM_BUILD_ROOT

mkdir -p $RPM_BUILD_ROOT%{_prefix}/ssl

make DESTDIR=$RPM_BUILD_ROOT install

# so PHP et all can find it on 64 bit machines
rm -rf $RPM_BUILD_ROOT%{_prefix}/lib64
ln -s %{_prefix}/lib $RPM_BUILD_ROOT/%{_prefix}/lib64

ln -s %{_prefix}/lib/libcrypto-ea.so.%{_path_version} $RPM_BUILD_ROOT/%{_prefix}/lib/libcrypto.so.%{_path_version}
ln -s %{_prefix}/lib/libssl-ea.so.%{_path_version} $RPM_BUILD_ROOT/%{_prefix}/lib/libssl.so.%{_path_version}

## Symlink to system certs

%__rm -rf $RPM_BUILD_ROOT%{_opensslconfdir}/pki/tls/{cert.pem,certs,misc,private}
%__ln_s /etc/pki/tls/cert.pem $RPM_BUILD_ROOT%{_opensslconfdir}/pki/tls/
%__ln_s /etc/pki/tls/certs $RPM_BUILD_ROOT%{_opensslconfdir}/pki/tls/
%__ln_s /etc/pki/tls/misc $RPM_BUILD_ROOT%{_opensslconfdir}/pki/tls/
%__ln_s /etc/pki/tls/private $RPM_BUILD_ROOT%{_opensslconfdir}/pki/tls/

%clean
%{__rm} -rf $RPM_BUILD_ROOT

%pre

%files
%defattr(-,root,root,-)
%dir %{_prefix}/
%{_prefix}/bin
%{_prefix}/lib
%{_prefix}/lib64
%docdir %{_prefix}/man
%{_prefix}/ssl
%{_prefix}/etc
%{_prefix}/share
%config(noreplace) %{_opensslconfdir}/pki/tls/openssl.cnf
%attr(0755,root,root) %{_prefix}/lib/libcrypto-ea.so.%{_path_version}
%attr(0755,root,root) %{_prefix}/lib/libssl-ea.so.%{_path_version}

%files devel
%defattr(-,root,root)
%{_prefix}/include

%post -p /sbin/ldconfig

%postun -p /sbin/ldconfig

%changelog
* Wed Dec 09 2026 Cory McIntire <cory.mcintire@webpros.com> - 1.1.1w-11
- EA-13692: Patch ea-openssl11 for multiple CVEs:
  CVE-2024-2511 (Unbounded session cache growth in TLSv1.3 - do not cache sessions already marked not_resumable and clear the flag on internally duplicated sessions)
  CVE-2026-107496 (Infinite loop in EC key generation with a group order of 1 - reject the invalid effective order in ec_key_simple_generate_key())
  CVE-2026-107493 (Double free in PEM_X509_INFO_read_bio() with a caller-supplied stack - on failure remove and free only the entries added by the call)
  CVE-2026-84786 (NULL pointer dereference in the DANE "2 1 0" check - check the last untrusted certificate, or the leaf itself when a self-signed leaf was replaced by its trust store copy, against DANE-TA SPKI records)

* Thu Oct 01 2026 Cory McIntire <cory.mcintire@webpros.com> - 1.1.1w-10
- EA-13575: Patch ea-openssl11 for multiple CVEs:
  CVE-2026-84782 (DTLS retransmits handshake messages from a stale buffer offset - reset init_off before resending a buffered message and skip retransmission while a handshake write is still suspended)
  CVE-2026-35189 (Excessive memory allocation in relative CRLDP processing - defer building the full distribution point name until a CRL is matched against the certificate)
  CVE-2026-54872 (Timing side-channel in scalar multiplication for non-NIST EC curves - pad the secret scalar to a fixed width in ec_scalar_mul_ladder())
  CVE-2026-75806 (Unauthenticated and undersized DTLS 1.2 AEAD record causes DoS - reject records shorter than the explicit IV and tag overhead before AEAD processing)
  CVE-2026-77696 (Timing side-channel in SM2 signature generation - fixed-width nonce and constant-time arithmetic in sm2_sig_gen())

* Wed Aug 26 2026 Cory McIntire <cory@cpanel.net> - 1.1.1w-9
- EA-13540: Patch ea-openssl11 for multiple CVEs:
  CVE-2026-54874 (Excessive memory use buffering DTLS records for a future epoch - copy only the record's own on-wire bytes into the queue entry instead of taking ownership of the entire live read buffer, and lower the unprocessed_rcds queue limit from 100 to 16)
  CVE-2026-63072 (Heap buffer overflow in CMS key unwrapping - size the AES-WRAP-PAD unwrap output buffer for the inlen worst case that the RFC 5649 integrity-failure paths write and cleanse)

* Tue Jun 16 2026 Cory McIntire <cory@cpanel.net> - 1.1.1w-8
- EA-13462: Patch ea-openssl11 for multiple CVEs:
  CVE-2026-45447 (Heap use-after-free in PKCS7_verify() - pop and free each BIO in the p7bio chain on the error path instead of BIO_free_all() over a chain whose tail may be caller-owned)
  CVE-2026-34180 (Heap buffer over-read in ASN.1 content parsing - reject length values that do not fit in an int before passing to ASN1_STRING_set() and c2i_ASN1_OBJECT() from asn1_ex_c2i())
  CVE-2026-7383 (Heap buffer overflow in ASN.1 multibyte string conversion - range-check the BMPSTRING/UNIVERSALSTRING output size and the UTF-8 byte-count accumulator in ASN1_mbstring_ncopy())
  CVE-2026-9076 (Out-of-bounds read in CMS password-based decryption - reject KEK ciphers with a block size below 4 octets in kek_unwrap_key())
  CVE-2026-42766 (NULL pointer dereference in CMS password-based decryption when the optional keyDerivationAlgorithm is absent from PasswordRecipientInfo)

* Mon Apr 13 2026 Cory McIntire <cory@cpanel.net> - 1.1.1w-7
- EA-13406: Patch ea-openssl11 for multiple CVEs:
  CVE-2026-28387 (Memory management fix in dane_match_cert() - use X509_free() instead of OPENSSL_free() on mcert)
  CVE-2026-28388 (NULL Dereference When Delta CRL Lacks CRL Number Extension)
  CVE-2026-28389 (NULL deref in ecdh_cms_set_shared_info via crafted CMS EnvelopedData with missing KeyEncryptionAlgorithmIdentifier parameters)
  CVE-2026-28390 (NULL deref in rsa_cms_decrypt via missing RSA-OAEP SourceFunc parameters in CMS KeyTransportRecipientInfo)

* Thu Jan 29 2026 Cory McIntire <cory@cpanel.net> - 1.1.1w-6
- EA-13327: Patch ea-openssl11 for multiple CVEs:
  CVE-2025-68160 (Heap out-of-bounds write in BIO_f_linebuffer on short writes)
  CVE-2025-69418 (Unauthenticated/unencrypted trailing bytes with low-level OCB function calls)
  CVE-2025-69419 (Out of bounds write in PKCS12_get_friendlyname())
  CVE-2025-69420 (Missing ASN1_TYPE validation in TS_RESP_verify_response() function)
  CVE-2025-69421 (NULL Pointer Dereference in PKCS12_item_decrypt_d2i_ex function)
  CVE-2026-22795 (Missing ASN1_TYPE validation in PKCS#12 parsing)
  CVE-2026-22796 (ASN1_TYPE Type Confusion in the PKCS7_digest_from_attributes() function)

* Tue Oct 22 2024 Cory McIntire <cory@cpanel.net> - 1.1.1w-5
- EA-13156: Patch ea-openssl11 for CVE-2025-9230

* Tue Jul 09 2024 Cory McIntire <cory@cpanel.net> - 1.1.1w-4
- EA-12205: Patch ea-openssl11 for CVE-2024-4741

* Fri Apr 07 2024 Cory McIntire <cory@cpanel.net> - 1.1.1w-3
- EA-12071: Update ea-openssl11 for CVE-2023-5678 (additional patch) and CVE-2024-0727

* Thu Nov 16 2023 Cory McIntire <cory@cpanel.net> - 1.1.1w-2
- EA-11818: Update ea-openssl11 for CVE-2023-5678

* Mon Sep 11 2023 Cory McIntire <cory@cpanel.net> - 1.1.1w-1
- EA-11665: Update ea-openssl11 from v1.1.1v to v1.1.1w
	- Fix POLY1305 MAC implementation corrupting XMM registers on Windows (CVE-2023-4807)

* Tue Aug 01 2023 Cory McIntire <cory@cpanel.net> - 1.1.1v-1
- EA-11578: Update ea-openssl11 from v1.1.1u to v1.1.1v
	- Fix excessive time spent checking DH q parameter value (CVE-2023-3817)
	- Fix DH_check() excessive time with over sized modulus (CVE-2023-3446)

* Tue May 30 2023 Cory McIntire <cory@cpanel.net> - 1.1.1u-1
- EA-11449: Update ea-openssl11 from v1.1.1t to v1.1.1u
    - Possible DoS translating ASN.1 object identifiers (CVE-2023-2650)

* Tue Apr 04 2023 Julian Brown <julian.brown@cpanel.net> - 1.1.1t-2
- ZC-10047: Do not build on Ubuntu 22

* Tue Feb 07 2023 Cory McIntire <cory@cpanel.net> - 1.1.1t-1
- EA-11213: Update ea-openssl11 from v1.1.1s to v1.1.1t
- X.400 address type confusion in X.509 GeneralName (CVE-2023-0286)
- Timing Oracle in RSA Decryption (CVE-2022-4304)
- Use-after-free following BIO_new_NDEF (CVE-2023-0215)
- Double free after calling PEM_read_bio_ex (CVE-2022-4450)

* Wed Nov 02 2022 Cory McIntire <cory@cpanel.net> - 1.1.1s-1
- EA-11035: Update ea-openssl11 from v1.1.1q to v1.1.1s

* Tue Jul 05 2022 Cory McIntire <cory@cpanel.net> - 1.1.1q-1
- EA-10811: Update ea-openssl11 from v1.1.1p to v1.1.1q

* Tue Jun 21 2022 Cory McIntire <cory@cpanel.net> - 1.1.1p-1
- EA-10773: Update ea-openssl11 from v1.1.1o to v1.1.1p
- The c_rehash script allows command injection (CVE-2022-2068)

* Tue May 03 2022 Cory McIntire <cory@cpanel.net> - 1.1.1o-1
- EA-10676: Update ea-openssl11 from v1.1.1n to v1.1.1o

* Tue Mar 15 2022 Cory McIntire <cory@cpanel.net> - 1.1.1n-1
- EA-10564: Update ea-openssl11 from v1.1.1m to v1.1.1n
- Infinite loop in BN_mod_sqrt() reachable when parsing certificates (CVE-2022-0778)

* Tue Dec 28 2021 Dan Muey <dan@cpanel.net> - 1.1.1m-2
- ZC-9589: Update DISABLE_BUILD to match OBS

* Thu Dec 16 2021 Cory McIntire <cory@cpanel.net> - 1.1.1m-1
- EA-10363: Update ea-openssl11 from v1.1.1l to v1.1.1m

* Thu Aug 26 2021 Cory McIntire <cory@cpanel.net> - 1.1.1l-1
- EA-10072: Update ea-openssl11 from v1.1.1k to v1.1.1l

* Thu Mar 25 2021 Cory McIntire <cory@cpanel.net> - 1.1.1k-1
- EA-9664: Update ea-openssl11 from v1.1.1j to v1.1.1k

* Mon Feb 22 2021 Cory McIntire <cory@cpanel.net> - 1.1.1j-1
- EA-9590: Update ea-openssl11 from v1.1.1i to v1.1.1j
  Null pointer deref in X509_issuer_and_serial_hash() (CVE-2021-23841)
  Incorrect SSLv2 rollback protection (CVE-2021-23839)
  Integer overflow in CipherUpdate (CVE-2021-23840)

* Thu Dec 10 2020 Cory McIntire <cory@cpanel.net> - 1.1.1i-1
- EA-9478: Update ea-openssl11 from v1.1.1h to v1.1.1i

* Fri Sep 25 2020 Cory McIntire <cory@cpanel.net> - 1.1.1h-1
- EA-9320: Update ea-openssl11 from v1.1.1g to v1.1.1h

* Wed Sep 16 2020 Tim Mullin <tim@cpanel.net> - 1.1.1g-3
- EA-9303: Fix ea-openssl11 directory removal flags

* Thu May 07 2020 Julian Brown <julian.brown@cpanel.net> - 1.1.1g-2
- ZC-6733: Get it to build on C8

* Tue Apr 21 2020 Cory McIntire <cory@cpanel.net> - 1.1.1g-1
- EA-9017: Update ea-openssl11 from v1.1.1f to v1.1.1g

* Thu Apr 02 2020 Cory McIntire <cory@cpanel.net> - 1.1.1f-1
- EA-8961: Update ea-openssl11 from v1.1.1e to v1.1.1f

* Fri Mar 27 2020 Cory McIntire <cory@cpanel.net> - 1.1.1e-1
- EA-8946: Update ea-openssl11 from v1.1.1d to v1.1.1e

* Wed Sep 25 2019 Julian Brown <julian.brown@cpanel.net> - 1.1.1d-1
- ZC-5506: Create ea-openssl11 package for openssl v1.1.1

