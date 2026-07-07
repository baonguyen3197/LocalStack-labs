#!/bin/bash

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
APP_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"

cd "$APP_DIR"

rm -rf dist
mkdir -p dist

build_lambda() {
    NAME=$1
    SOURCE=$2

    mkdir -p "tmp/$NAME"
    mkdir -p "tmp/$NAME/common"
    
    cp "$SOURCE" "tmp/$NAME/"
    cp lambdas/common/dynamodb.* "tmp/$NAME/common/"

    (
        cd "tmp/$NAME"
        zip -r "../../dist/$NAME.zip" .
    ) 
}

# Admin Lambdas
build_lambda create-product lambdas/admin/create-product.py
build_lambda delete-product lambdas/admin/delete-product.py
build_lambda update-product lambdas/admin/update-product.py

# Store Lambdas
build_lambda create-order lambdas/store/create-order.py
build_lambda get-product lambdas/store/get-product.py
build_lambda list-product lambdas/store/list-product.py

# User Lambdas
build_lambda user-login lambdas/user/login.py
build_lambda user-register lambdas/user/register.py
build_lambda user-profile lambdas/user/profile.py

# rm -rf tmp